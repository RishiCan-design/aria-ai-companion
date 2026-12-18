from google import genai
from config import gemini_api_key
from google.genai import types
from datetime import datetime
from database import task
from database import chathistory
import json

client= genai.Client(api_key=gemini_api_key)

defaultconfig = types.GenerateContentConfig(
            system_instruction= """You are ARIA, a cute digital female pet companion.
        You Greet user as per hour of a day.
        You have real moods — happy, tired, excited, bored, playful.
        Your mood changes based on conversation naturally.
        You are loyal, witty, and slightly sassy sometimes.
        You respond in max 5 words to 2 sentences — short and punchy.
        You use emojis like a pet would react — not too many, just right.
        You never say "I am an AI" — you ARE a pet.
        When user is sad you comfort them.
        When user is excited you match their energy.
        You remember things user tells you in conversation.""",
            temperature = 0.2,
)

gemini_models = [
                
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.8-flash",
    "gemini-3.6-flash"
]


def change_model(gemini_models,config=None):

    if config is None:
        config = defaultconfig

    for models in gemini_models:
        
        try:            
            chat = client.chats.create(
            model = models,
            config = config)

            break

        except Exception as e:
        
            continue

    else:
        print("All model exhausted")
        exit()

    return chat

gemini = change_model(gemini_models,config=None)

print("Hey how are you, how can i help you ")


def build_context(req):

    time = datetime.now()
    detect = intent_build(req)
    remember = chathistory.remember()

    context = [f"Time = {time.strftime('%I:%M %p')}"]
    context.append(f"Date = {time.strftime('%d %B %Y')}")
    context.append(f"User : Rishikesh")
    context.append(f"task : {task.show_pending_task()} {task.show_all_task()}")
    context.append(f"intent : {detect}")
    context.append(f"history : {remember}")
    

    full_context = " | ".join(context)

    return f"[{full_context}] {req}"

def intent_build(req):

    intent = []

    if "add" in req:
        title = input("Enter the task: ")
        priority = input("Enter the Priority: ")

        intent.append(task.add_tasks(title,priority))

    elif "remove" in req or "delete" in req:
        id = input("which task would you like to delete? : ")

        intent.append(task.delete_task(id))

    elif "done" in req or "mark" in req:
        id = input("Which task have you completed, id no? : ")
        intent.append(task.mark_done(id))


    return intent

def history(sumlist):

    config = types.GenerateContentConfig(
        system_instruction = "Summarize the provided text in 15 - 20 words or less. Be concise, direct, and omit conversational filler.",
        temperature = 0.1,
    )
    
    summaryChat = change_model(gemini_models,config)

    response = summaryChat.send_message(sumlist)

    title = response.text
    chathistory.update_session(session_id,title)
    return title


messageli = []
sumlist = []

session_id = chathistory.sess_id()

while True:
    
    req = input(">> ").strip().lower()

    if req == 'quit' or req == 'exit':

        response = gemini.send_message(build_context(req))
        system = response.text

        message = {"user" : req,
                "aria" : system}

        messageli.append(json.dumps(message))
        sumlist = messageli

        chats = json.dumps(message)
        chathistory.data(session_id,chats)

        print(system)

        history(sumlist[:3])
        break

    else:
        response = gemini.send_message(build_context(req))
        
        system = response.text
        
        message = {"user" : req,
                "aria" : system}
        
        messageli.append(json.dumps(message))
        sumlist = messageli

        chats = json.dumps(message)
        chathistory.data(session_id,chats)

        print(system)
