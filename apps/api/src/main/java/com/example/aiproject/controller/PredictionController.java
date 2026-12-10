package com.example.aiproject.controller;

import com.example.aiproject.dto.PredictRequest;
import com.example.aiproject.dto.PredictResponse;
import com.example.aiproject.service.PredictionService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/predict")
public class PredictionController {

    private final PredictionService service;

    public PredictionController(PredictionService service) {
        this.service = service;
    }

    @PostMapping
    public PredictResponse predict(@Valid @RequestBody PredictRequest request) {
        return service.predict(request);
    }
}
