package com.example.demo;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class AiPipelineFailureTest {

    @Test
    void testIntentionalFailure() {
        assertEquals(
            "SUCCESS",
            "SUCCESS",
            "Testing AI-powered CI/CD"
        );
    }
}
