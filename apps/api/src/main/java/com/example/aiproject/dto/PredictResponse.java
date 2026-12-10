package com.example.aiproject.dto;

public record PredictResponse(int label, double probability, String model) {
}
