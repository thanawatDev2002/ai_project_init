package com.example.aiproject.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.client.RestClient;

@Configuration
public class AiServiceConfig {

    @Bean
    RestClient aiServiceRestClient(RestClient.Builder builder, AiServiceProperties props) {
        return builder.baseUrl(props.baseUrl()).build();
    }
}
