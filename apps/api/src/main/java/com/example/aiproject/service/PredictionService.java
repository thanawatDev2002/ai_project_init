package com.example.aiproject.service;

import com.example.aiproject.dto.PredictRequest;
import com.example.aiproject.dto.PredictResponse;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;

@Service
public class PredictionService {

    private final RestClient client;

    public PredictionService(RestClient aiServiceRestClient) {
        this.client = aiServiceRestClient;
    }

    public PredictResponse predict(PredictRequest request) {
        return client.post()
                .uri("/v1/predict")
                .contentType(MediaType.APPLICATION_JSON)
                .body(request)
                .retrieve()
                .body(PredictResponse.class);
    }
}
