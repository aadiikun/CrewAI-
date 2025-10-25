from crewai import Agent
from tools import yt_tool
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()
#Creating a senior blog content researcher
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "fake_key_for_crewai")
groq_api_key=os.getenv("GROQ_API_KEY")


llm = ChatGroq(groq_api_key=groq_api_key, model_name="llama-3.1-8b-instant")

blog_researcher=Agent(

    role='Blog researcher from Youtube Videos',
    goal='get relevant video content for the topic{topic} from youtube channel',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in AI,Data Science,Machine Learning and GenAI"
    ),
    tools=[yt_tool],
    allow_delegation=True,
    llm=llm
)


#Creating a senior blog writer agent with YT tool

blog_writer=Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT Channel',
    memory=True,
    verbose=True,
    backstory=(
        """
With a flair for simplifying complex topics, you craft engaging narratives that captivate and educate ,bringing new discoveries to light in an accessible manner.
"""
    ),
    tools=[yt_tool],
    allow_delegation=True,
    llm=llm
)

