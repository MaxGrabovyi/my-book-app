# =====================================================================
# 🔐 НАЛАШТУВАННЯ GMAIL ТА ЛОГУВАННЯ
# =====================================================================
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USE_SSL"] = False
app.config["MAIL_USERNAME"] = "maxgrabovi000@gmail.com"
app.config["MAIL_PASSWORD"] = "trvu ddtg cggo owmm"  # Або твій актуальний пароль додатку
app.config["MAIL_DEFAULT_SENDER"] = app.config["MAIL_USERNAME"]