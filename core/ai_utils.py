import google.generativeai as genai
import json
from django.conf import settings

# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)


class InterviewEngine:
    def __init__(self, student_name, target_role, skills, history=None):

        self.model = genai.GenerativeModel('gemini-2.5-flash')

        self.instruction = f"""
        You are an expert technical recruiter.
        Interviewing: {student_name} for the role of {target_role}.
        Skills: {skills}.

        RULES:
        1. Keep questions short and conversational.
        2. Progress from Intro → Technical → Behavioral.
        3. Ask skill-based questions.
        """

        # ✅ CONVERT SESSION HISTORY → GEMINI FORMAT
        chat_history = []

        if history:
            for h in history:
                chat_history.append({
                    "role": "user",
                    "parts": [h["user"]]
                })
                chat_history.append({
                    "role": "model",
                    "parts": [h["ai"]]
                })

        self.chat = self.model.start_chat(history=chat_history)

    # ================= NEXT QUESTION =================
    def get_next_question(self, user_response, behavioral_data=None):
        try:
            prompt = f"{self.instruction}\n\nStudent Answered: {user_response}. "

            if behavioral_data:
                prompt += f"Observations: {behavioral_data}. "

            prompt += "Ask the next interview question."

            response = self.chat.send_message(prompt)

            if not response.text:
                return "Explain one of your technical skills in detail."

            return response.text

        except Exception as e:
            print("Gemini Error:", e)
            return "Tell me about a project you worked on."

    # ================= FINAL REPORT =================
    def generate_final_report(self):
        try:
            prompt = """
            The interview is over. Analyze the entire conversation.

            Return ONLY JSON:
            {
                "score": 85,
                "summary": "3 line evaluation",
                "is_authentic": true
            }
            """

            response = self.chat.send_message(prompt)

            clean = response.text.replace('```json', '').replace('```', '').strip()

            return json.loads(clean)

        except Exception as e:
            print("Report Error:", e)

            return {
                "score": 70,
                "summary": "Average performance. Needs improvement.",
                "is_authentic": True
            }