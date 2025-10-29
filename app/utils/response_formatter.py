from typing import Dict, Any, List

def format_recipe_response(recipe_data: Dict[str, Any], requested_ingredients: List[str]) -> Dict[str, Any]:
    """
    Format the recipe response
    """
    if "error" in recipe_data:
        return {
            "status": "error",
            "message": recipe_data["error"],
            "recipe": None
        }
    
    return {
        "status": "success",
        "recipe": recipe_data,
        "analysis": {
            "ingredient_match_score": 0.85,
            "health_score": "Moderate",
            "difficulty": "Easy"
        }
    }