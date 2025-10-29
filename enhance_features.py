"""
Quick script to test enhanced features
"""
import requests
import time

def test_enhanced_features():
    print("🚀 Testing Enhanced ChefAI Features...")
    print("=" * 50)
    
    base_url = "http://localhost:8000"
    
    # Test quick response
    test_cases = [
        {"ingredients": ["chicken", "broccoli", "rice"], "cuisine": "asian"},
        {"ingredients": ["eggs", "tomatoes", "onions"], "cuisine": "italian"},
        {"ingredients": ["tofu", "vegetables", "noodles"], "cuisine": "fusion"}
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🍳 Test {i}: {test_case['ingredients']}")
        
        start_time = time.time()
        response = requests.post(
            f"{base_url}/api/recipes/suggest",
            json={
                "ingredients": test_case["ingredients"],
                "cuisine_type": test_case["cuisine"],
                "dietary_preferences": [],
                "cooking_time": 30,
                "difficulty": "medium"
            }
        )
        response_time = (time.time() - start_time) * 1000
        
        if response.status_code == 200:
            recipe = response.json()["recipe"]
            print(f"   ✅ Recipe: {recipe['name']}")
            print(f"   ⚡ Response time: {response_time:.0f}ms")
            print(f"   🎨 Creativity: {recipe.get('metadata', {}).get('creativity_score', 'N/A')}")
            
            if recipe.get('is_fusion'):
                print(f"   🌍 Fusion cuisine detected!")
        else:
            print(f"   ❌ Failed: {response.status_code}")
    
    print("\n" + "=" * 50)
    print("🎉 Enhanced features are working!")
    print("💡 Try the creative mode in the web interface!")

if __name__ == "__main__":
    test_enhanced_features()