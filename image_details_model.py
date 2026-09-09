from typing import List
from pydantic import BaseModel, Field


class ImageDetailsModel(BaseModel):
    title: str = Field(
        description="Set an appropriate title for the analyzed image."
    )
    description: str = Field(
        description="Provide a detailed description of your analysis of the image here."
    )
    labels: List[str] = Field(
        description="Define three main labels for the analyzed image."
    )
