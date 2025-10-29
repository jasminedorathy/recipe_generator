import streamlit as st
import requests
import json
from typing import List, Dict
import time
import random
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="ChefAI - Creative Recipe Assistant",
    page_icon="👨‍🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS for creative styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        background: linear-gradient(45deg, #FF6B35, #FF8E53);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        font-weight: bold;
    }
    .creative-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    .fusion-badge {
        background: linear-gradient(45deg, #FF6B35, #F7931E);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: bold;
        display: inline-block;
        margin: 0.2rem;
    }
    .quick-response {
        background: #e3f2fd;
        border-left: 4px solid #2196F3;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        animation: fadeIn 0.5s ease-in;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .ingredient-pill {
        background: #4CAF50;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        margin: 0.2rem;
        display: inline-block;
        font-size: 0.9rem;
    }
    .recipe-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid #FF6B35;
    }
    .ingredient-list {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 5px;
    }
    .success-msg {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .chat-user {
        background-color: #e3f2fd;
        padding: 0.5rem 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
        text-align: right;
    }
    .chat-assistant {
        background-color: #f5f5f5;
        padding: 0.5rem 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

class ChefAIClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
    
    def suggest_recipe(self, ingredients: List[str], **kwargs):
        # FIXED: Corrected syntax error in payload
        payload = {
            "ingredients": ingredients,
            "dietary_preferences": kwargs.get('dietary_preferences') or [],
            "cuisine_type": kwargs.get('cuisine_type') or "any",
            "cooking_time": kwargs.get('cooking_time') or 30,
            "difficulty": kwargs.get('difficulty') or "medium"
        }

        payload = {k: v for k, v in payload.items() if v is not None}
        
        try:
            response = requests.post(
                f"{self.base_url}/api/recipes/suggest",
                json=payload,
                timeout=30
            )
            return response.json()
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def chat(self, message: str, conversation_history: List[Dict]):
        payload = {
            "message": message,
            "conversation_history": conversation_history or []
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=15
            )
            if response.status_code == 200:
                return response.json()
            else:
                return {"status": "error", "response": f"API Error: {response.status_code}"}
        except Exception as e:
            return {"status": "error", "response": f"Connection Error: {str(e)}"}
    
    def health_check(self):
        try:
            response = requests.get(f"{self.base_url}/api/health", timeout=5)
            return response.status_code == 200
        except:
            return False

def initialize_session_state():
    """Initialize all session state variables"""
    if 'conversation_history' not in st.session_state:
        st.session_state.conversation_history = []
    if 'last_recipe' not in st.session_state:
        st.session_state.last_recipe = None
    if 'creative_mode' not in st.session_state:
        st.session_state.creative_mode = True
    if 'recipe_history' not in st.session_state:
        st.session_state.recipe_history = []
    if 'favorite_recipes' not in st.session_state:
        st.session_state.favorite_recipes = []
    if 'dietary_preferences' not in st.session_state:
        st.session_state.dietary_preferences = []
    if 'cuisine_type' not in st.session_state:
        st.session_state.cuisine_type = "Any"
    if 'cooking_time' not in st.session_state:
        st.session_state.cooking_time = 30
    if 'difficulty' not in st.session_state:
        st.session_state.difficulty = "Medium"

def display_enhanced_recipe(recipe):
    """Display recipe with enhanced creative elements"""
    
    # Recipe header with creative badges
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"## {recipe['name']}")
        
        # Creative badges
        if recipe.get('is_fusion'):
            st.markdown('<span class="fusion-badge">🌍 FUSION CUISINE</span>', unsafe_allow_html=True)
        creativity_score = recipe.get('metadata', {}).get('creativity_score', '0%')
        if creativity_score > '80%':
            st.markdown('<span class="fusion-badge">🎨 HIGHLY CREATIVE</span>', unsafe_allow_html=True)
        elif creativity_score > '60%':
            st.markdown('<span class="fusion-badge">✨ CREATIVE</span>', unsafe_allow_html=True)
    
    with col2:
        st.metric("Creativity Score", recipe.get('metadata', {}).get('creativity_score', '85%'))
        st.metric("Response Time", recipe.get('preparation_time', '<50ms'))
    
    # Creative elements section
    if recipe.get('creative_elements'):
        with st.expander("🎨 Creative Elements", expanded=True):
            for element in recipe['creative_elements']:
                st.write(f"• {element}")
    
    # Seasonal tip
    if recipe.get('seasonal_tip'):
        st.info(recipe['seasonal_tip'])
    
    # Enhanced ingredients section
    st.subheader("📝 Magical Ingredients")
    st.markdown('<div class="ingredient-list">', unsafe_allow_html=True)
    for i, ingredient in enumerate(recipe['ingredients']):
        emoji = random.choice(["✨", "🌟", "🎯", "🔥", "💫"])
        st.write(f"{emoji} {ingredient}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Instructions section
    st.subheader("👨‍🍳 Creative Instructions")
    for i, instruction in enumerate(recipe['instructions'], 1):
        st.markdown(f'<div class="recipe-card"><strong>Step {i}:</strong> {instruction}</div>', 
                  unsafe_allow_html=True)
    
    # Nutrition and tips in columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Nutrition Information")
        for key, value in recipe['nutrition_info'].items():
            st.write(f"**{key.title()}:** {value}")
    
    with col2:
        st.subheader("💡 Cooking Tips")
        for tip in recipe['cooking_tips']:
            st.write(f"• {tip}")
    
    # Interactive recipe actions
    st.subheader("🎯 Recipe Actions")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("💾 Save to Favorites", use_container_width=True):
            if recipe not in st.session_state.favorite_recipes:
                st.session_state.favorite_recipes.append(recipe)
                st.success("Recipe saved to favorites!")
    
    with col2:
        if st.button("🛒 Shopping List", use_container_width=True):
            shopping_list = "\n".join([f"• {ing}" for ing in recipe['ingredients']])
            st.code(shopping_list, language='text')
    
    with col3:
        if st.button("🔄 New Variation", use_container_width=True):
            st.rerun()
    
    with col4:
        if st.button("📋 Copy Recipe", use_container_width=True):
            recipe_text = f"{recipe['name']}\n\nIngredients:\n" + "\n".join(recipe['ingredients']) + "\n\nInstructions:\n" + "\n".join(recipe['instructions'])
            st.code(recipe_text, language='text')
    
    # Recipe history
    if st.session_state.recipe_history:
        with st.expander("📚 Recent Recipes", expanded=False):
            for i, past_recipe in enumerate(st.session_state.recipe_history[-5:]):
                st.write(f"{i+1}. {past_recipe['name']}")

def enhanced_chat_interface():
    """Enhanced chat interface with quick responses"""
    st.subheader("💬 Creative Cooking Chat")
    
    # Quick action buttons
    st.write("**Quick Actions:**")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🍳 Cooking Tips", use_container_width=True):
            st.session_state.chat_input = "Give me some cooking tips"
            st.rerun()
    
    with col2:
        if st.button("🌱 Healthy Ideas", use_container_width=True):
            st.session_state.chat_input = "Healthy cooking ideas"
            st.rerun()
    
    with col3:
        if st.button("🎨 Creative Inspiration", use_container_width=True):
            st.session_state.chat_input = "Creative cooking inspiration"
            st.rerun()
    
    with col4:
        if st.button("🚀 Quick Recipes", use_container_width=True):
            st.session_state.chat_input = "Quick and easy recipe ideas"
            st.rerun()
    
    # Enhanced chat display
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.conversation_history:
            if message["role"] == "user":
                st.markdown(f'<div class="chat-user"><strong>You:</strong> {message["content"]}</div>', 
                          unsafe_allow_html=True)
            else:
                # Creative assistant responses
                st.markdown(f'<div class="chat-assistant"><strong>ChefAI:</strong> {message["content"]}</div>', 
                          unsafe_allow_html=True)
                # Add quick response indicator for fast responses
                if "response_time" in message:
                    st.caption(f"⚡ Responded in {message['response_time']}")
    
    # Enhanced chat input
    chat_input = st.text_input(
        "Ask me anything about cooking...", 
        key="chat_input",
        placeholder="Type your cooking question or 'help' for ideas..."
    )
    
    if chat_input:
        # Add user message with timestamp
        user_message = {
            "role": "user", 
            "content": chat_input,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        st.session_state.conversation_history.append(user_message)
        
        # Get enhanced AI response
        start_time = time.time()
        response = client.chat(chat_input, st.session_state.conversation_history)
        response_time = f"{(time.time() - start_time) * 1000:.0f}ms"
        
        if response.get("status") == "success":
            ai_message = {
                "role": "assistant", 
                "content": response["response"],
                "response_time": response_time
            }
            st.session_state.conversation_history.append(ai_message)
            st.rerun()
        else:
            # Fallback response if API fails
            ai_message = {
                "role": "assistant", 
                "content": "I'd love to help you with your cooking question! What ingredients do you have available?",
                "response_time": response_time
            }
            st.session_state.conversation_history.append(ai_message)
            st.rerun()

def main():
    # Initialize session state
    initialize_session_state()
    
    # Enhanced header
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<h1 class="main-header">👨‍🍳 Creative ChefAI</h1>', unsafe_allow_html=True)
        st.markdown("### Your AI-Powered Culinary Innovation Studio 🎨")
    
    # Initialize client
    client = ChefAIClient()
    
    # Check API health
    if not client.health_check():
        st.error("🚨 Backend API is not running. Please start the FastAPI server first.")
        st.info("**To start the server:**")
        st.code("python start_server.py")
        st.info("**Then return here and refresh the page**")
        return
    
    st.success("✅ Backend API is connected and healthy!")
    
    # Creative mode toggle and settings in sidebar
    with st.sidebar:
        st.header("🎨 Creative Settings")
        
        creative_mode = st.toggle("Enable Creative Mode", value=True, 
                                 help="Get innovative fusion recipes and creative suggestions")
        st.session_state.creative_mode = creative_mode
        
        # Quick recipe suggestions
        st.subheader("🚀 Quick Ideas")
        quick_ideas = st.selectbox(
            "Try these combinations:",
            ["Chicken + Broccoli + Rice", 
             "Eggs + Tomatoes + Onions",
             "Pasta + Garlic + Olive Oil",
             "Beef + Potatoes + Carrots",
             "Tofu + Vegetables + Rice",
             "Fish + Lemon + Herbs",
             "Mushrooms + Spinach + Cream"]
        )
        
        if st.button("🎯 Use Quick Idea", use_container_width=True):
            ingredients = quick_ideas.split(" + ")
            st.session_state.quick_ingredients = ingredients
            st.rerun()
    
    # Enhanced ingredient input and preferences
    with st.sidebar:
        st.header("🍳 Your Ingredients")
        
        # Use quick ingredients if set
        default_ingredients = ""
        if 'quick_ingredients' in st.session_state:
            default_ingredients = ", ".join(st.session_state.quick_ingredients)
        
        ingredient_input = st.text_input(
            "Enter your ingredients (comma-separated):",
            value=default_ingredients,
            placeholder="e.g., chicken, broccoli, garlic, rice"
        )
        
        # Display ingredients as pills
        if ingredient_input:
            ingredients = [ing.strip() for ing in ingredient_input.split(",") if ing.strip()]
            st.write("**Your Ingredients:**")
            for ingredient in ingredients:
                st.markdown(f'<span class="ingredient-pill">{ingredient}</span>', unsafe_allow_html=True)
        
        # Additional preferences
        st.header("⚙️ Preferences")
        
        dietary_options = st.multiselect(
            "Dietary Preferences:",
            ["Vegetarian", "Vegan", "Gluten-Free", "Dairy-Free", "Low-Carb", "Keto"],
            default=st.session_state.dietary_preferences
        )
        st.session_state.dietary_preferences = dietary_options
        
        cuisine_type = st.selectbox(
            "Cuisine Type:",
            ["Any", "Italian", "Mexican", "Chinese", "Indian", "Mediterranean", "American", "Thai", "Japanese", "Fusion"],
            index=0 if st.session_state.cuisine_type == "Any" else 
                 ["Italian", "Mexican", "Chinese", "Indian", "Mediterranean", "American", "Thai", "Japanese", "Fusion"].index(st.session_state.cuisine_type) + 1
        )
        st.session_state.cuisine_type = cuisine_type
        
        cooking_time = st.slider(
            "Max Cooking Time (minutes):",
            min_value=10,
            max_value=120,
            value=st.session_state.cooking_time,
            step=5
        )
        st.session_state.cooking_time = cooking_time
        
        difficulty = st.selectbox(
            "Difficulty Level:",
            ["Easy", "Medium", "Hard"],
            index=["Easy", "Medium", "Hard"].index(st.session_state.difficulty)
        )
        st.session_state.difficulty = difficulty
        
        # Generate recipe button
        generate_recipe = st.button(
            "🎨 Generate Creative Recipe" if creative_mode else "🍳 Generate Recipe",
            type="primary",
            use_container_width=True,
            disabled=not ingredient_input
        )
    
    # Main content area with tabs
    tab1, tab2, tab3 = st.tabs(["🎯 Recipe Generator", "💬 Creative Chat", "⭐ Favorites"])
    
    with tab1:
        if generate_recipe and ingredient_input:
            ingredients = [ing.strip() for ing in ingredient_input.split(",") if ing.strip()]
            
            with st.spinner("🧠 Creating something amazing for you..."):
                # Show quick response immediately
                with st.chat_message("assistant"):
                    st.markdown('<div class="quick-response">🎯 Got your ingredients! Crafting a creative recipe...</div>', unsafe_allow_html=True)
                
                # Generate recipe - FIXED: Single clean implementation
                result = client.suggest_recipe(
                    ingredients=ingredients,
                    dietary_preferences=st.session_state.dietary_preferences,
                    cuisine_type=st.session_state.cuisine_type if st.session_state.cuisine_type != "Any" else "any",
                    cooking_time=st.session_state.cooking_time,
                    difficulty=st.session_state.difficulty.lower()
                )

                # DEBUG: Check what we're sending to API
                st.write("🔍 Debug - API Response:", result)
                
                # Handle API response - FIXED: Clean single implementation
                if isinstance(result, dict):
                    if result.get("status") == "success":
                        recipe = result["recipe"]
                        st.session_state.last_recipe = recipe
                        st.session_state.recipe_history.append(recipe)
                        
                        st.balloons()
                        st.success("✨ **Creative Recipe Generated!**")
                        display_enhanced_recipe(recipe)
                        
                    elif "name" in result and "ingredients" in result:
                        # Direct recipe response
                        recipe = result
                        st.session_state.last_recipe = recipe
                        st.session_state.recipe_history.append(recipe)
                        st.balloons()
                        st.success("✨ **Creative Recipe Generated!**")
                        display_enhanced_recipe(recipe)
                        
                    else:
                        st.error(f"Failed to generate recipe: {result.get('message', 'Unknown error. Response: ' + str(result))}")
                else:
                    st.error(f"Invalid response type: {type(result)}")
                
        elif not ingredient_input and generate_recipe:
            st.warning("Please enter some ingredients first!")
        else:
            # Welcome message with creative suggestions
            st.info("""
            **Welcome to Creative ChefAI!** 🎨
            
            Ready to transform your ingredients into culinary masterpieces? Here's how:
            
            1. **Enter your ingredients** in the sidebar
            2. **Set your preferences** (dietary, cuisine, etc.)
            3. **Click 'Generate Creative Recipe'** for amazing results!
            4. **Chat with ChefAI** for cooking advice and inspiration
            
            Try the quick ideas in the sidebar for instant inspiration! 🚀
            """)
            
            # Show last recipe if available
            if st.session_state.last_recipe:
                st.subheader("📖 Your Last Creation")
                display_enhanced_recipe(st.session_state.last_recipe)
    
    with tab2:
        enhanced_chat_interface()
    
    with tab3:
        st.subheader("⭐ Your Favorite Recipes")
        
        if not st.session_state.favorite_recipes:
            st.info("You haven't saved any favorite recipes yet. Generate some recipes and click 'Save to Favorites'!")
        else:
            for i, recipe in enumerate(st.session_state.favorite_recipes):
                with st.expander(f"{i+1}. {recipe['name']}", expanded=False):
                    st.write(f"**Cuisine:** {recipe.get('metadata', {}).get('cuisine', 'Various')}")
                    st.write(f"**Difficulty:** {recipe.get('metadata', {}).get('difficulty', 'Medium')}")
                    
                    if st.button(f"View Recipe {i+1}", key=f"view_{i}"):
                        st.session_state.last_recipe = recipe
                        st.rerun()
                    
                    if st.button(f"Remove {i+1}", key=f"remove_{i}"):
                        st.session_state.favorite_recipes.pop(i)
                        st.rerun()

# Global client instance
client = ChefAIClient()

if __name__ == "__main__":
    main()