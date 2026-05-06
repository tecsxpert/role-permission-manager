package com.internship_tool.controller;

import com.internship_tool.service.AiServiceClient;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/test-ai")
public class AiTestController {

    private final AiServiceClient aiServiceClient;

    public AiTestController(AiServiceClient aiServiceClient) {
        this.aiServiceClient = aiServiceClient;
    }

    @GetMapping("/describe")
    public String testDescribe() {
        return aiServiceClient.describeRole("admin");
    }

    @GetMapping("/recommend")
    public String testRecommend() {
        return aiServiceClient.recommendPermissions("admin");
    }
}