import datetime
from responses import responses
print("-------------------------------------")
print("       AI RULE-BASED CHATBOT         ")
print("-------------------------------------")
print("Hello, I'm your Chatbot!!")
print("Type bye to exit!!\n")
while True:
    user_input = input("YOU : ").lower()
    if any(word in user_input for word in responses["greeting"]):
        print("BOT : Hello, Nice to meet youhh!!")
    elif any(word in user_input for word in responses["name"]):
        print("BOT : I'm a Rule-Based ChatBot")
    elif any(word in user_input for word in responses["creator"]):
        print("BOT : I was Created by the Likhitha for the CodSoft Internship!!")
    elif any(word in user_input for word in responses["time"]):
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("BOT : Current Time :", current_time)
    elif any(word in user_input for word in responses["help"]):
        print("BOT : You can greet me, ask questions, and you can feel free to chat with me in your lonely time..!!")
    elif "python" in user_input:
        print("BOT : Python is a popular programming language and it is used for both AI and Data Science!! And it is one of the most used and efficient language..!!")
    elif "ai" in user_input:
        print("BOT : AI stands for Artificial Intelligence. And it allows machines to simulate human intelligence")
    elif "joke" in user_input:
        print("BOT : Why do programmers prefer dark mode?? Because light attracts bugs !! HAHAA!!")
    elif "purpose" in user_input:
        print("BOT : My purpose is to demonstrate RUle-Based Chatbot!! And i will answer your questions alsoo...")
    elif "thank" in user_input:
        print("BOT : You're Welcome... And also no thanks between us!!")
    elif "codsoft" in user_input:
        print("BOT : CODSOFT provides internships in various domains such as AI, ML, Data Science, Python , Java Programming, UI/UX Designs,, etc....!!")
    elif user_input == "bye":
        print("BOT : Byeehh!! Have a Nice Day..!!")
        break 
    else:
        print("I can't understand your question. You can ask me later after i developed completely.. Thanks for your Patience..!!")