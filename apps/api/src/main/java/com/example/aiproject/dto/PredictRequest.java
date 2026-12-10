package com.example.aiproject.dto;

import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

import java.util.List;

public record PredictRequest(
        @NotEmpty @Size(max = 512) List<@NotNull Double> features
) {
}
