package com.internship_tool.service;

import org.springframework.http.*;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import org.springframework.http.client.SimpleClientHttpRequestFactory;

import java.util.HashMap;
import java.util.Map;

@Service
public class AiServiceClient {

    private final RestTemplate restTemplate;
    private final String BASE_URL = "http://localhost:5000";

    public AiServiceClient() {
        SimpleClientHttpRequestFactory factory = new SimpleClientHttpRequestFactory();
        factory.setConnectTimeout(10000);
        factory.setReadTimeout(10000);

        this.restTemplate = new RestTemplate(factory);
    }

    public String describeRole(String role) {
        try {
            String url = BASE_URL + "/describe";

            Map<String, String> request = new HashMap<>();
            request.put("role", role);

            ResponseEntity<Map> response = restTemplate.postForEntity(url, request, Map.class);

            return extractData(response);

        } catch (Exception e) {
            System.out.println("[AI ERROR] describeRole: " + e.getMessage());
            return null;
        }
    }

    public String recommendPermissions(String role) {
        try {
            String url = BASE_URL + "/recommend";

            Map<String, String> request = new HashMap<>();
            request.put("role", role);

            ResponseEntity<Map> response = restTemplate.postForEntity(url, request, Map.class);

            return extractData(response);

        } catch (Exception e) {
            System.out.println("[AI ERROR] recommendPermissions: " + e.getMessage());
            return null;
        }
    }

    public Map generateReport(String role, String permissions) {
        try {
            String url = BASE_URL + "/generate-report";

            Map<String, String> request = new HashMap<>();
            request.put("role", role);
            request.put("permissions", permissions);

            ResponseEntity<Map> response = restTemplate.postForEntity(url, request, Map.class);

            if (response.getBody() != null && (Boolean) response.getBody().get("success")) {
                return (Map) response.getBody().get("data");
            }

        } catch (Exception e) {
            System.out.println("[AI ERROR] generateReport: " + e.getMessage());
        }

        return null;
    }

    private String extractData(ResponseEntity<Map> response) {
        if (response.getBody() != null && (Boolean) response.getBody().get("success")) {
            Map data = (Map) response.getBody().get("data");

            if (data.containsKey("description")) {
                return data.get("description").toString();
            }

            if (data.containsKey("permissions")) {
                return data.get("permissions").toString();
            }
        }

        return null;
    }
}