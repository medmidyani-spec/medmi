#!/usr/bin/env python3
"""
MedMi - Medical Chatbot
A simple medical information chatbot that provides general health guidance.
"""

import os
import sys
from typing import List, Dict
from colorama import Fore, Style, init

# Initialize colorama for colored terminal output
init(autoreset=True)

class MedMiChatbot:
    def __init__(self):
        self.conversation_history: List[Dict[str, str]] = []
        self.medical_knowledge = {
            "headache": "For headaches, try rest, hydration, and over-the-counter pain relievers. If severe or persistent, consult a healthcare provider.",
            "fever": "For fever, stay hydrated, rest, and consider fever reducers. Seek medical attention if temperature exceeds 103°F (39.4°C) or persists.",
            "cough": "For coughs, stay hydrated, use honey, and consider cough drops. See a doctor if cough persists over 3 weeks or includes blood.",
            "cold": "For common cold, rest, stay hydrated, and use saline nasal sprays. Most colds resolve in 7-10 days.",
            "flu": "For flu symptoms, rest, hydrate, and consider antiviral medication within 48 hours of onset. Seek medical care if symptoms worsen.",
            "stomach pain": "For mild stomach pain, try rest, clear liquids, and avoid solid foods temporarily. Seek immediate care for severe pain.",
            "allergies": "For allergies, identify and avoid triggers, use antihistamines, and consider consulting an allergist for severe cases.",
            "stress": "For stress management, try deep breathing, exercise, adequate sleep, and consider speaking with a mental health professional.",
            "insomnia": "For sleep issues, maintain a regular sleep schedule, avoid screens before bed, and create a comfortable sleep environment.",
            "anxiety": "For anxiety, practice relaxation techniques, exercise regularly, and consider professional help if symptoms interfere with daily life."
        }
        
    def get_medical_advice(self, symptoms: str) -> str:
        """Provide general medical advice based on symptoms."""
        symptoms_lower = symptoms.lower()
        
        # Check for exact matches first
        for condition, advice in self.medical_knowledge.items():
            if condition in symptoms_lower:
                return f"🏥 {advice}\n\n⚠️  IMPORTANT: This is general information only. Always consult with a healthcare professional for proper diagnosis and treatment."
        
        # Generic response for unrecognized symptoms
        return ("🏥 I understand you're experiencing some health concerns. While I can provide general information, "
                "it's important to consult with a healthcare professional for proper evaluation and treatment.\n\n"
                "⚠️  For emergencies, please call your local emergency number immediately.\n"
                "📞 For non-emergency medical advice, contact your healthcare provider or a telehealth service.")
    
    def display_welcome(self):
        """Display welcome message."""
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}🏥 Welcome to MedMi - Your Medical Information Assistant 🏥")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}⚠️  DISCLAIMER: This chatbot provides general health information only.")
        print(f"{Fore.YELLOW}   Always consult healthcare professionals for medical advice.")
        print(f"{Fore.YELLOW}   In emergencies, call your local emergency number immediately.")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}Type 'quit', 'exit', or 'bye' to end the conversation.")
        print(f"{Fore.GREEN}Type 'help' to see available topics.")
        print()
    
    def display_help(self):
        """Display available topics."""
        print(f"{Fore.CYAN}📋 I can provide general information about:")
        topics = list(self.medical_knowledge.keys())
        for i, topic in enumerate(topics, 1):
            print(f"{Fore.WHITE}  {i}. {topic.title()}")
        print(f"{Fore.CYAN}\nJust describe your symptoms or ask about any health topic!")
        print()
    
    def chat(self):
        """Main chat loop."""
        self.display_welcome()
        
        while True:
            try:
                # Get user input
                user_input = input(f"{Fore.BLUE}You: {Style.RESET_ALL}").strip()
                
                # Check for exit commands
                if user_input.lower() in ['quit', 'exit', 'bye', 'q']:
                    print(f"{Fore.CYAN}🏥 Thank you for using MedMi! Take care of your health! 🏥")
                    break
                
                # Check for help command
                if user_input.lower() in ['help', 'h']:
                    self.display_help()
                    continue
                
                # Skip empty input
                if not user_input:
                    continue
                
                # Add to conversation history
                self.conversation_history.append({"role": "user", "content": user_input})
                
                # Get medical advice
                response = self.get_medical_advice(user_input)
                
                # Add response to history
                self.conversation_history.append({"role": "assistant", "content": response})
                
                # Display response
                print(f"\n{Fore.GREEN}MedMi: {Style.RESET_ALL}{response}\n")
                
            except KeyboardInterrupt:
                print(f"\n{Fore.CYAN}🏥 Goodbye! Stay healthy! 🏥")
                break
            except Exception as e:
                print(f"{Fore.RED}❌ An error occurred: {e}")
                print(f"{Fore.YELLOW}Please try again or type 'quit' to exit.")

def main():
    """Main function to run the chatbot."""
    try:
        chatbot = MedMiChatbot()
        chatbot.chat()
    except Exception as e:
        print(f"{Fore.RED}❌ Failed to start MedMi chatbot: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()