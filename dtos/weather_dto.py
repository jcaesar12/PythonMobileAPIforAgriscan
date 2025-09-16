from pydantic import BaseModel

class WeatherDTO(BaseModel):
    name: str
    temperature: float
    humidity: int
    wind_speed: float
    condition: str

class WeatherResponseDTO(BaseModel):
    temperature: float
    humidity: float
    condition: str
    location: str
    timestamp: str
