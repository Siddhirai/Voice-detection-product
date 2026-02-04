AI_CONFIDENCE_SCAM_THRESHOLD = 0.75
CRITICAL_AI_CONFIDENCE = 0.85
LOW_CONFIDENCE_THRESHOLD = 0.6

# product_logic.py
# Converts ML output into user-friendly product decisions

def product_decision(ml_result):
    classification = ml_result["classification"]
    confidence = ml_result["confidence"]

    # Voice Safety Score
    if classification == "HUMAN":
        safety_score = int(70 + confidence * 30)
    else:
        safety_score = int(40 - confidence * 40)

    safety_score = max(0, min(100, safety_score))

    # Scam Risk Flags
    scam_alert = classification == "AI" and confidence >= AI_CONFIDENCE_SCAM_THRESHOLD
    critical_risk = classification == "AI" and confidence >= CRITICAL_AI_CONFIDENCE
    uncertain_voice = confidence < LOW_CONFIDENCE_THRESHOLD

    # Recommended Usage
    if critical_risk:
        recommendation = (
            "High risk detected. This voice is very likely AI-generated. "
            "Do not share OTPs, banking details, or personal information."
        )
    elif scam_alert:
        recommendation = (
            "This voice may be AI-generated. Avoid sensitive or financial conversations."
        )
    elif uncertain_voice:
        recommendation = (
            "Voice authenticity is unclear. Please verify the speaker using another method."
        )
    else:
        recommendation = (
            "This voice appears safe for normal communication."
        )

    # Explanation
    explanation = (
        f"The system classified this voice as {classification} "
        f"with {int(confidence * 100)}% confidence. "
        f"Safety rules were applied to convert model confidence into a real-world risk assessment."
    )

    return {
        "voice_safety_score": safety_score,
        "scam_alert": scam_alert,
        "recommended_usage": recommendation,
        "explanation": explanation
    }


# Test block
if __name__ == "__main__":
    test_input = {
        "classification": "AI",
        "confidence": 0.82
    }

    print(product_decision(test_input))
