import json
from scrapegraphai.graphs import SmartScraperGraph
from dotenv import load_dotenv
import openai
import os
from pydantic import BaseModel, Field

load_dotenv()

openai.api_key = os.environ["OPENROUTER_API_KEY"]

# Define the configuration for the scraping pipeline
graph_config = {
    "llm": {
        "api_key": openai.api_key,
        "model": "openai/gpt-4o-mini",
        # "model": "openai/gpt-oss-20b:free",
        "base_url": "https://openrouter.ai/api/v1",
    },
    "verbose": True,
    "headless": True,
    "html2text": {
        "ignore_links": False,
        # "ignore_images": False,
        "body_width": 0,  # Không wrap text
        # "single_line_break": True,
    }
}

class Schema(BaseModel):
    name: str
    price: str
    description: str
    link: str = Field(description="absolute URL of the product page")
    image_url: str = Field(description="URL of the product image")

def crawl(source: str):
    # Create the SmartScraperGraph instance
    smart_scraper_graph = SmartScraperGraph(
        prompt="""Trích xuất thông tin tên, giá, mô tả, đường dẫn sản phẩm và đường dẫn hình ảnh của sản phẩm. 
        Lưu ý: Đường dẫn sản phẩm phải là URL tuyệt đối.
        """,
        source=source,
        config=graph_config,
        schema=Schema,
    )

    # Run the pipeline
    result = smart_scraper_graph.run()

    # print(json.dumps(result, indent=4))

    with open("result.txt", "w") as f:
        f.write(str(result))

    return result