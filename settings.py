# Project: AgriVibes MCP Multi Agent Orchestration
# Maintained By: D.K.C.N Gomes
# Year: 2026

"""Settings, read once from .env in this folder. Variables already set in the environment win."""

import os

from dotenv import load_dotenv

load_dotenv()

API = os.getenv("AGRIVIBE_API", "http://127.0.0.1:8000")
# Seconds to wait for one chat turn. A decision question whose knowledge agent runs many searches
# has taken two minutes, and a timeout looks like a broken app.
TIMEOUT = float(os.getenv("AGRIVIBE_TIMEOUT", "180"))

# Who the backend acts for. The backend decides this from its own .env; this copy, kept in sync by
# hand, is only for the page and the log. It is never sent: the backend would not accept it anyway.
FARMER_ID = os.getenv("FARMER_ID", "frm_gampaha_007")
FARMER_NAME = os.getenv("FARMER_NAME", "Domingo")

# Shown on the empty chat; a click sends the question. The last three fail or stall on purpose.
SUGGESTIONS = [
    "What are my registered fields?",
    "Is my Minneriya paddy field stressed?",
    "Should I spray fungicide on my Minneriya field this week?",
    "What is the urea rate for Bg 352?", 
    "Is field SL-PADDY-SAT-FAIL stressed?", # Test: the knowledge agent finds no satellite data for this field, so it fails.
    "Has it rained much on field SL-PADDY-WEATHER-FAIL?", # Test: the knowledge agent finds no weather data for this field, so it fails.
    "Should I apply urea on field SL-PADDY-SLOW this week?", # Test: the knowledge agent finds satellite and weather data, but the backend stalls for 2 minutes before it answers.
    "Should I spray?", # Test: the knowledge agent finds saved requirements for the field with saved data
    
]
