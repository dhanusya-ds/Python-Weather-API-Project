from auth import authenticate
from weather import main as weather_main

if authenticate():
    weather_main()