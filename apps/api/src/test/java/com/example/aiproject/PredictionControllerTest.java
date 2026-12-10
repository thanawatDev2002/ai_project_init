package com.example.aiproject;

import com.example.aiproject.controller.PredictionController;
import com.example.aiproject.dto.PredictResponse;
import com.example.aiproject.service.PredictionService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.when;
import static org.springframework.http.MediaType.APPLICATION_JSON;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@WebMvcTest(PredictionController.class)
class PredictionControllerTest {

    @Autowired
    MockMvc mvc;

    @MockitoBean
    PredictionService service;

    @Test
    void returnsPrediction() throws Exception {
        when(service.predict(any())).thenReturn(new PredictResponse(1, 0.92, "sklearn"));

        mvc.perform(post("/api/predict").contentType(APPLICATION_JSON)
                        .content("{\"features\":[1.0,2.0]}"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.label").value(1));
    }

    @Test
    void rejectsEmptyFeatures() throws Exception {
        mvc.perform(post("/api/predict").contentType(APPLICATION_JSON)
                        .content("{\"features\":[]}"))
                .andExpect(status().isBadRequest());
    }
}
