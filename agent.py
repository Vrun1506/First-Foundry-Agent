# Before running the sample
# pip install azure-ai-projects>=2.0.0
    
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
    
my_endpoint="https://history-ai-hub.services.ai.azure.com/api/projects/ai-skillsfest"
    
project_client = AIProjectClient(
     endpoint=my_endpoint,
     credential=DefaultAzureCredential(),
)
    
my_agent = "computing-historian"
my_version = "1"
    
openai_client = project_client.get_openai_client()
    
# Reference the agent to get a response in a loop
while True:
    prompt = input("Enter a prompt for the agent (or type quit to exit): ")
    if prompt.strip().lower() == "quit":
        print("Exiting.")
        break

    response = openai_client.responses.create(
        input=[{"role": "user", "content": prompt}],
        extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
    )

    print(f"Response output: {response.output_text}")