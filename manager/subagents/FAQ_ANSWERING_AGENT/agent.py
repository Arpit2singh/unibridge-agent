from google.adk.agents import Agent 
import sys
import os

# Add proj1/manager parent folder to path
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import re
import chromadb
  
client = chromadb.CloudClient(
  api_key='ck-75gQF3S7VYJjktWPPv1wFsTwyumLK4aqZAuNoUEQMVfm',
  tenant='df3f74e7-f6e4-4bc4-bccf-d5def4ae600b',
  database='proj1_FAQ_database'
)

collection = client.get_collection(name="faq_collection") 
# FAQ_DB = {
#     "exam_date": "Mid-term exams start on 15th September.",
#     "library_hours": "The library is open from 9 AM to 7 PM, Monday to Saturday.",
#     "fee_last_date": "The last date to pay semester fees is 10th September.",
#     "course_advisor": "You can contact your course advisor at advisor@university.edu.",
#     "syllabus": "The syllabus is available on the university portal under 'Academics > Courses'."
# }

faq_data = [
    {"question": "exam date", "answer": "Mid-term exams start on 15th September."},
    {"question": "library hours", "answer": "Library is open from 9 AM to 7 PM, Mon-Sat."},
    {"question": "fee last date", "answer": "Last date to pay semester fees is 10th September."}
]

for idx , faq in enumerate(faq_data):
    collection.add(
        documents=[faq["answer"]],
        metadatas=[{"question" : faq["question"]}],
        ids=[str(idx)]
    )
    


    


# def querySolver(query : str)->dict:
#     query_lower = query.lower() 
#     for key , answer in FAQ_DB.items():
#         key_clean = key.replace("_" , " ").lower()
        
#         if key_clean in query_lower or any(word in key_clean for word in query_lower.split()):
#             return {answer : answer}
#         return {"answer": "Sorry, I couldn’t find anything related to your question."}
    
# print(querySolver("when is my exam date?"))
# print(querySolver("exam"))
# print(querySolver("last date of fee submission"))

def querySolver(query : str)->dict:
    result = collection.query(
        query_texts=[query] ,
        n_results=1
    )
    answer = result['documents'][0][0]
    print(answer)
    return {"answer": answer}

# query = "bhai ye bata exam ki maa kab chode ??"
# res = querySolver(query)
# print(res) 

FAQ_ANSWERING_AGENT = Agent(
    name = "FAQ_ANSWERING_AGENT" , 
    model="gemini-2.0-flash",
    description="an agent which answer on frequent asked question" , 
    instruction="you are the helpful agent which provide answer from the knowledge using subagents -querySolver",
    tools=[querySolver]
)