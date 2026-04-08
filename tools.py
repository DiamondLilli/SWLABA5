# ---------------------------
# CALCULATOR TOOL
# ---------------------------
def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Error in calculation"


# ---------------------------
# WEATHER TOOL (MOCK)
# ---------------------------
def weather(city):
    return f"Weather in {city}: Sunny, 30°C"


# ---------------------------
# SUMMARIZER TOOL
# ---------------------------
def summarize(text):
    if len(text) <= 50:
        return text
    return text[:50] + "..."