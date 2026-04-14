def generate_alert(rf_pred, iso_pred):
    if rf_pred == 1 or iso_pred == -1:
        return "🚨 ALERT: Threat Detected"
    else:
        return "✅ Normal Activity"