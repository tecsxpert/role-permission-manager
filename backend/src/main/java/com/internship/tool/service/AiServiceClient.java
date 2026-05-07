package com.internship.tool.service;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.*;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import org.springframework.boot.web.client.RestTemplateBuilder;

import java.time.Duration;
import java.util.HashMap;
import java.util.Map;

@Service
public class AiServiceClient {

    private final RestTemplate restTemplate;

    @Value("${ai.service.base-url:http://localhost:5000}")
    private String baseUrl;

    public AiServiceClient(RestTemplateBuilder builder) {
        this.restTemplate = builder
                .connectTimeout(Duration.ofSeconds(10))
                .readTimeout(Duration.ofSeconds(10))
                .build();
    }

    private HttpEntity<Map<String, String>> buildRequest(Map<String, String> body) {
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        return new HttpEntity<>(body, headers);
    }

    // ----------------------------
    // DESCRIBE
    // ----------------------------
    public String describeRole(String role) {
        try {
            Map<String, String> body = new HashMap<>();
            body.put("role", role);

            ResponseEntity<String> response = restTemplate.postForEntity(
                baseUrl + "/describe", buildRequest(body), String.class
            );
            return response.getBody();

        } catch (Exception e) {
            System.err.println("[AiServiceClient] describeRole failed: " + e.getMessage());
            return null;
        }
    }

    // ----------------------------
    // RECOMMEND
    // ----------------------------
    public String recommendPermissions(String role) {
        try {
            Map<String, String> body = new HashMap<>();
            body.put("role", role);

            ResponseEntity<String> response = restTemplate.postForEntity(
                baseUrl + "/recommend", buildRequest(body), String.class
            );
            return response.getBody();

        } catch (Exception e) {
            System.err.println("[AiServiceClient] recommendPermissions failed: " + e.getMessage());
            return null;
        }
    }

    // ----------------------------
    // GENERATE REPORT
    // ----------------------------
    public String generateReport(String role, String permissions) {
        try {
            Map<String, String> body = new HashMap<>();
            body.put("role", role);
            body.put("permissions", permissions);

            ResponseEntity<String> response = restTemplate.postForEntity(
                baseUrl + "/generate-report", buildRequest(body), String.class
            );
            return response.getBody();

        } catch (Exception e) {
            System.err.println("[AiServiceClient] generateReport failed: " + e.getMessage());
            return null;
        }
    }
}