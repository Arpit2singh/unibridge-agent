from google.adk.agents import LlmAgent
from pydantic import Field, BaseModel

class Summary_With_Flowchart(BaseModel):
    summary: str = Field(
        description="Summary of the given file and text"
    )
    flowchart_image_url: str = Field(
        description="URL or path of the generated flowchart image"
    ) 


    

RESEARCH_SUMMARIZER_AGENT = LlmAgent(
    name="RESEARCH_SUMMARIZER_AGENT",
    model="gemini-2.0-flash",
    description="Research summarizer Agent that also generates flowchart images",
    instruction="""
    You are a helpful assistant that takes in either text or a document file and generates:
    1. A concise summary of its content.
    2. A flowchart illustrating the key steps, processes, or logical flow from the content.
    
    If a file is provided, first extract the relevant text.
    Summarize the main points clearly and briefly.
    Then generate a flowchart description and create an image for it.
    Return the summary text and a publicly accessible URL or path to the flowchart image.
    Focus on clarity and usefulness in both summary and flowchart.
    
    and give the data in this json  format   structure : 
    {
        "summary" : "summary of the given text"
    }
    """,
    output_schema=Summary_With_Flowchart,
    output_key="result",
)
