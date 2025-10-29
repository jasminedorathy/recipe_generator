from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import logging
import json
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="ChefAI Recipe API",
    description="AI-powered recipe suggestion engine",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import model
try:
    from app.models.recipe_model import RecipeModel
    recipe_model = RecipeModel()
except ImportError as e:
    logger.warning(f"Using mock model: {e}")
    from app.models.recipe_model import MockRecipeModel
    recipe_model = MockRecipeModel()

class RecipeRequest(BaseModel):
    ingredients: List[str]
    dietary_preferences: Optional[List[str]] = None
    cuisine_type: Optional[str] = None
    cooking_time: Optional[int] = None
    difficulty: Optional[str] = None

class ChatMessage(BaseModel):
    message: str
    conversation_history: Optional[List[dict]] = None

@app.get("/")
async def root():
    return {
        "message": "ChefAI Recipe API is running!", 
        "status": "healthy",
        "model_loaded": recipe_model.model_loaded
    }

@app.post("/api/recipes/suggest")
async def suggest_recipe(request: RecipeRequest):
    """
    Suggest recipes based on ingredients and preferences
    """
    try:
        logger.info(f"Received recipe request: {request.dict()}")
        
        recipe = recipe_model.generate_recipe(
            ingredients=request.ingredients,
            dietary_preferences=request.dietary_preferences,
            cuisine_type=request.cuisine_type,
            cooking_time=request.cooking_time,
            difficulty=request.difficulty
        )
        
        return {
            "status": "success",
            "recipe": recipe,
            "analysis": {
                "ingredient_usage": f"Uses {len(request.ingredients)} of your ingredients",
                "health_score": "Moderate"
            }
        }
        
    except Exception as e:
        logger.error(f"Error generating recipe: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error generating recipe: {str(e)}")

@app.post("/api/chat")
async def chat_with_chef(message: ChatMessage):
    """
    Chat endpoint for conversational recipe interactions
    """
    try:
        response = recipe_model.chat(
            message=message.message,
            conversation_history=message.conversation_history or []
        )
        
        return {
            "response": response,
            "status": "success"
        }
        
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")

@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "model_loaded": recipe_model.model_loaded,
        "service": "ChefAI Recipe API"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)