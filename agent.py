
from detector import analyze_url
from predict_ml import predict_url


def run_agent(url):
    workflow_log = [
        "Stage 1: Received URL for analysis."
    ]

    # Step 1: Rule-based analysis
    analysis = analyze_url(url)

    if analysis["status"] == "Invalid URL":
        workflow_log.append("Stage 2: URL validation failed.")

        return {
            **analysis,
            "workflow_log": workflow_log,
            "indicators_found": len(analysis["reasons"]),
            "ml_result": None
        }

    workflow_log.append(
        "Stage 2: Rule-based URL analysis completed."
    )

    # Step 2: Machine-learning analysis
    ml_result = predict_url(url)

    workflow_log.append(
        "Stage 3: Machine-learning analysis completed."
    )

    # Step 3: Compare the two assessments
    rule_status = analysis["status"]
    ml_status = ml_result["prediction"]

    rule_score = float(analysis["risk_score"])
    ml_score = float(ml_result["phishing_probability"]) * 100

    if rule_status == "Likely Phishing" or ml_status == "Likely Phishing":
        final_status = "Likely Phishing"
    elif rule_status == "Suspicious":
        final_status = "Suspicious"
    elif (
        rule_status == "Likely Legitimate"
        and ml_status == "Likely Legitimate"
    ):
        final_status = "Likely Legitimate"
    else:
        final_status = "Suspicious"

    reasons = list(analysis["reasons"])

    if rule_status != ml_status:
        reasons.append(
            "The rule-based detector and ML model disagree. "
            "Review both assessments carefully."
        )
    else:
        reasons.append(
            f"Both methods returned the same category: {rule_status}."
        )

    workflow_log.append(
        "Stage 4: Results compared and final assessment generated."
    )

    return {
    **analysis,
    "status": final_status,
    "rule_status": rule_status,
    "ml_status": ml_status,
    "rule_score": rule_score,
    "ml_score": round(ml_score, 2),
    "risk_score": round((rule_score + ml_score) / 2),
    "reasons": reasons,
    "workflow_log": workflow_log,
    "indicators_found": len(reasons),
    "ml_result": ml_result,
    "final_explanation": (
        f"Final assessment: {final_status}. "
        f"Rule-based result: {rule_status}. "
        f"ML result: {ml_status}."
    )
}
