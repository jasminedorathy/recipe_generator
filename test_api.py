import requests
import json

def test_api():
    """Test the ChefAI API"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing ChefAI API...")
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/api/health")
        print(f"✅ Health check: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return
    
    # Test recipe generation
    test_data = {
        "ingredients": ["chicken", "onions", "garlic", "tomatoes"],
        "dietary_preferences": [],
        "cuisine_type": "italian",
        "cooking_time": 30,
        "difficulty": "easy"
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/recipes/suggest",
            json=test_data
        )
        print(f"✅ Recipe generation: {response.status_code}")
        result = response.json()
        
        if result["status"] == "success":
            recipe = result["recipe"]
            print(f"   Recipe: {recipe['name']}")
            print(f"   Ingredients: {len(recipe['ingredients'])} items")
            print(f"   Instructions: {len(recipe['instructions'])} steps")
        else:
            print(f"   Error: {result.get('message')}")
            
    except Exception as e:
        print(f"❌ Recipe generation failed: {e}")
    
    # Test chat
    try:
        chat_data = {
            "message": "How do I make this recipe healthier?",
            "conversation_history": []
        }
        
        response = requests.post(
            f"{base_url}/api/chat",
            json=chat_data
        )
        print(f"✅ Chat test: {response.status_code}")
        print(f"   Response: {response.json()['response'][:100]}...")
        
    except Exception as e:
        print(f"❌ Chat test failed: {e}")

if __name__ == "__main__":
    test_api()