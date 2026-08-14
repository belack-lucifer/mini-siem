RULES = [
    {"id":"AUTH-001","severity":"high","title":"SSH brute-force pattern","threshold":5,"event_type":"login_failed"},
    {"id":"AUTH-002","severity":"medium","title":"Account disabled","event_type":"account_disabled"},
    {"id":"PROC-001","severity":"medium","title":"Suspicious shell execution event","event_type":"suspicious_process"},
]
