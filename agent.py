from phi.agent import Agent
from phi.model.groq import Groq
from dotenv import load_dotenv
from phi.tools.yfinance import YFinanceTools

# loading environment variables
load_dotenv()

#initializing agent
agent = Agent(
    model = Groq(id='llama-3.3-70b-versatile'),
    tools = [YFinanceTools(stock_price=True , analyst_recommendations=True , stock_fundamentals=True)],
    show_tool_calls=True,
    markdown = True,
    instructions= ['give this data in tables'],
    debug_mode = True
    
)
agent.print_response('Summarize and compare analyst recommedations and fundamentals for TSLA and NVDA')