"""
Run all examples from one file.
"""

from Agents.multi_tools import multi_agent
from Agents.single_tool import agent
from Agents.api_agents import api_agent

if __name__ =="__main__":
    math_result = agent.invoke({"messages": [{"role": "user", "content": "What is the  (222) + (10/5)"}]})
    print("\n--- Example 1 ---")
    print(math_result["messages"][-1].content)    

    analyzer_result = agent.invoke({"messages": [{"role": "user", "content":"Analyze this paragraph: I love hollywood movies over bollywood. It has better storyline!"}]})
    print("\n--- Example 2 ---")
    print(analyzer_result["messages"][-1].content)
    
    date_result = agent.invoke({"messages": [{"role": "user", "content":"What will be the day after 20 from now and is there any special ocassion according to Indian calander?"}]})
    print("\n--- Example 3 ---")
    print(date_result["messages"][-1].content)
   

    shipping_result = multi_agent.invoke({"messages": [{"role": "user", "content": "Calculate the total cost if I buy 3 items priced at 499 each,and tell me the delivery date if shipping takes 7 days."}]})
    print("\n--- Multi Tool Example ---")
    print(shipping_result["messages"][-1].content[0]["text"])

    api_result = api_agent.invoke({"messages": [{"role": "user", "content": "Whats the weather in north india, state wise?"}]})
    print("\n--API example--")
    print(api_result["messages"][-1].content[0]["text"])

                                    
