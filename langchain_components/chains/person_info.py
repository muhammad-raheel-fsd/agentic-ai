from langchain_components.chat_llms.default_llm import get_default_llm
from langchain_components.prompt_template.elon_musk import (
    person_summary_prompt_template,
    elon_musk_information,
)

llm = get_default_llm("google")
chain = person_summary_prompt_template | llm
print(chain.invoke(input={"information": elon_musk_information}))