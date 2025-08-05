import os
from agents import Agent, Runner, set_tracing_disabled, set_default_openai_client, AsyncOpenAI
from dotenv import load_dotenv


# global level configuration

load_dotenv()
#-------------------------------------
set_tracing_disabled(disabled=True)
set_default_openai_api("chat_completions")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


#----------------------------------------

client = AsyncOpenAI(

    API_KEY=GEMINI_API_KEY ,
   base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )



#---------------------------------

agent = Agents(
    name= "my_agent",
    instructions= "hello",
    model="gemini-2.0-flash"
)

#------------------------------

response = Runner(agent, " hi, how are you")
rich.print(response.final_output)









#gp for sdk best
#gemini n claude entropic best for coding