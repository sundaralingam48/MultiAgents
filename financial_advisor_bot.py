!pip install -q google-generativeai

import os
from datetime import datetime
import google.generativeai as genai
from google.colab import userdata

genai.configure(api_key=userdata.get('GoogleAPIKey'))

model = genai.GenerativeModel('gemini-2.5-flash', generation_config={"temperature":0.3})


### agent 1: financial risk analyser
def risk_agent(user_input):
  print("\n [Risk analysis agent]")
  prompt = f"""
  You are a financial analyst. Based on user input analyze the financial situation and classify risk level (Low, Medium High)
  Also list top financial concerns in 2-3 lines 
  """

  response = model.generate_content(prompt + user_input)
  print(response.text)
  return response.text  

### agent 2
def investment_agent(risk_summary):
  print("\n [Investment advisor agent]")
  prompt = f"""
  You are a Investment advisor agent. Based on the financial risk summary suggest top 3 investment strategies.
  Keep the output confine to 2-3 lines and in bullet points.
  Financial risk summary: {risk_summary}
  """
  response = model.generate_content(prompt)
  print(response.text)
  return response.text

 ### agent 3 : planning agent (follow up agent)
def planning_agent(investment_plan):
    print("\n [Financial planning agent]")
    prompt = f"""
    You are a financial planner. Based on the financial risk and Investment advice what followup questions 
    should the financial  advicer ask to get more details. Keep the output to 2-3 lines and in bullet points.
    Financial risk summary: {risk_summary}
    Investment advice: {investment_plan}
    """
    response = model.generate_content(prompt)
    print(response.text)
    return response.text  

### Agent 4: Logger agent

def logger_agent(name, cid, input_text, summary, plan, followups):
    print("\n[Logger agent]")

    log_entry = f"""
    Time: {datetime.now()}
    Name: {name}
    Client ID: {cid}
    Input: {input_text}
    Summary: {summary}
    Plan: {plan}
    Follow-ups: {followups}
    """
    with open("financial_advisor_log.txt", "a") as f:
      f.write(log_entry) 

## user input

name = input("Enter your name: ")
cid = input("Enter your client ID: ")
user_input = input("Describe your financial situation( income, savings, debts, goals): ")


### run multi agent pipeline

## step1 - risk analysis

risk_summary = risk_agent(user_input)

## step2 - investment advice

investment_plan = investment_agent(risk_summary)

## step3 - follow-up questions

followups = planning_agent(investment_plan)

  ## step4 - log the conversation

logger_agent(name, cid, user_input, risk_summary, investment_plan, followups)

