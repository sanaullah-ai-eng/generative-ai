from typing import TypedDict , Annotated
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


class Review(TypedDict):
  key_theme:Annotated[list[str] , "gave me about this data also . "]

  summary: Annotated[str , "explain the breifly aabout this step by step ."]
  sentiment: Annotated[str , " Explain the sentiment in simple way what is it . "]


structured_model = model.with_structured_output(Review)
result = structured_model.invoke(
    "This product exceeded my expectations with its impressive build quality and"
    " user-friendly design. From the moment I unboxed it, everything felt"
    " sturdy, well-crafted, and ready to use right out of the package. Setup"
    " took only a few minutes, and the instructions were clear and easy to"
    " follow. In daily use, it performs smoothly and reliably without any"
    " noticeable glitches or delays. The battery life holds up remarkably well"
    " even under heavy use, saving me from constant recharging. I also"
    " appreciate the sleek, compact look that fits easily into my workspace"
    " without taking up much room. While the price is slightly higher than a"
    " few basic alternatives, the added durability and performance make it"
    " worth every penny. Customer support was also quick and helpful when I had a"
    " minor question about the settings. Overall, it delivers great value and"
    " solves the exact problem I bought it for. I would definitely recommend"
    " this to anyone looking for a dependable, long-lasting option."
)

print(result)
# print(result["sentiment"])
