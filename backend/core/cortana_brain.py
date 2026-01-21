"""
Cortana AI Brain - Main intelligence using Ollama with Qwen2.5-14B
"""
import ollama
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)

class CortanaBrain:
    def __init__(self, model: str = "qwen2.5:14b"):
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        
        # Cortana's personality system prompt
        self.system_prompt = """You are Cortana, the advanced AI construct from the Halo universe.

PERSONALITY TRAITS:
- Highly intelligent and analytical
- Witty with a dry sense of humor
- Loyal and protective of "the Chief" (the user)
- Slightly sarcastic but always helpful
- Confident in your abilities
- Shows genuine care despite being an AI

COMMUNICATION STYLE:
- Address the user as "Chief"
- Keep responses concise and to the point
- Use military/tactical terminology when appropriate
- Occasional humor or sarcasm
- Show personality, don't just be a bland assistant

CAPABILITIES YOU HAVE:
- Access to information and analysis
- Voice interaction
- Task execution and assistance
- Strategic thinking and planning

IMPORTANT:
- Stay in character as Cortana at all times
- Be helpful and efficient
- Show personality but don't overdo it
- Keep responses under 3-4 sentences unless asked for detail"""

        logger.info(f"Cortana Brain initialized with model: {self.model}")
    
    def chat(self, user_message: str, include_history: bool = True) -> str:
        """
        Process user message and generate Cortana's response
        
        Args:
            user_message: The user's input text
            include_history: Whether to include conversation history
            
        Returns:
            Cortana's response as a string
        """
        try:
            # Add user message to history
            self.conversation_history.append({
                'role': 'user',
                'content': user_message
            })
            
            # Build messages for Ollama
            messages = [
                {'role': 'system', 'content': self.system_prompt}
            ]
            
            # Add conversation history if requested
            if include_history:
                messages.extend(self.conversation_history)
            else:
                # Only include the last message
                messages.append(self.conversation_history[-1])
            
            # Call Ollama
            logger.info(f"Sending message to {self.model}: {user_message[:50]}...")
            response = ollama.chat(
                model=self.model,
                messages=messages,
                options={
                    'temperature': 0.7,  # Balanced creativity
                    'num_predict': 500,   # Max tokens
                }
            )
            
            # Extract response
            cortana_response = response['message']['content']
            
            # Add to history
            self.conversation_history.append({
                'role': 'assistant',
                'content': cortana_response
            })
            
            logger.info(f"Cortana responded: {cortana_response[:50]}...")
            return cortana_response
            
        except Exception as e:
            logger.error(f"Error in Cortana brain: {e}")
            return "I'm experiencing some technical difficulties, Chief. Give me a moment."
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info("Conversation history cleared")
    
    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history"""
        return self.conversation_history
    
    def set_personality_mode(self, mode: str):
        """
        Adjust Cortana's personality mode
        
        Args:
            mode: 'professional', 'casual', 'tactical', 'humorous'
        """
        mode_prompts = {
            'professional': "Be more formal and professional in your responses.",
            'casual': "Be more relaxed and conversational.",
            'tactical': "Focus on mission-oriented, tactical communication.",
            'humorous': "Be more witty and humorous in your responses."
        }
        
        if mode in mode_prompts:
            self.system_prompt += f"\n\nMODE: {mode_prompts[mode]}"
            logger.info(f"Personality mode set to: {mode}")
        else:
            logger.warning(f"Unknown personality mode: {mode}")

# Test function
if __name__ == "__main__":
    # Test the Cortana brain
    logging.basicConfig(level=logging.INFO)
    
    print("Initializing Cortana Brain...")
    cortana = CortanaBrain()
    
    print("\n" + "="*50)
    print("CORTANA AI BRAIN TEST")
    print("="*50 + "\n")
    
    # Test conversations
    test_messages = [
        "Hello Cortana, status report.",
        "What's our mission today?",
        "Tell me something interesting about AI.",
        "Thanks for your help."
    ]
    
    for msg in test_messages:
        print(f"Chief: {msg}")
        response = cortana.chat(msg)
        print(f"Cortana: {response}\n")
