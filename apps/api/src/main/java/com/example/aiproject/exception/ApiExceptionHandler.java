package com.example.aiproject.exception;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClientResponseException;

import java.util.Map;

@RestControllerAdvice
public class ApiExceptionHandler {

    @ExceptionHandler(RestClientResponseException.class)
    ResponseEntity<Map<String, String>> upstreamError(RestClientResponseException ex) {
        return ResponseEntity.status(ex.getStatusCode())
                .body(Map.of("error", "ai-service returned an error", "detail", ex.getResponseBodyAsString()));
    }

    @ExceptionHandler(ResourceAccessException.class)
    ResponseEntity<Map<String, String>> upstreamUnreachable(ResourceAccessException ex) {
        return ResponseEntity.status(503)
                .body(Map.of("error", "ai-service unreachable"));
    }
}
