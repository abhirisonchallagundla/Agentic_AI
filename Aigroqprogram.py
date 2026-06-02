#Ai Agentic with groq ai model
#pip install groq
from groq import Groq
class AIGROQAgent:
    def __init__(self,api_key,model_name="llama-3.3-70b-versatile"):
        self.client = Groq(api_key=api_key)
        self.model_name = model_name
    def generate_response(self,prompt):
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024,
            temperature=0.7
        )
        return response.choices[0].message.content
    #Agent task execution process
    def execute_task(self,task_details):
        task_prompt=f"""
        your are an autonoous ai agent.
        Task
        {task_details}
        provide the solve this task in step by step manner.
        """
        return self.generate_response(task_prompt)
    #learning /reflection process
    def learn_from_experience(self,experience_details):
        learning_prompt=f"""
        you are an autonomous Ai Agent.
        Analyze the following experience
        and provide insights for improvement.

        Experience
        {experience_details}
        reflect on this experience and provide insights for improvement.
        """
        return self.generate_response(learning_prompt)

if __name__ == "__main__":
    API_key=" "
    agent=AIGROQAgent(API_key)

    #prompt=input("Enter your prompt: ")
    #response=agent.generate_response(prompt)
    #print("AI Response:", response)

# prompt1="provide the top 3 bike companies list with details"
# response1=agent.execute_task(prompt1)
# print("AI Task Response:", response1)

prompt2="students enjoyyed hands-on AI demos but struggled with R programming. how can we improve the learning experience for R programming in future workshops?"
response2=agent.learn_from_experience(prompt2)
print("AI Learning Response:", response2)
