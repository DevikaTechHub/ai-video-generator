from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from openai import RateLimitError

from app.story_service import generate_storyboard


app = FastAPI(
    title="VisionForge AI API",
    description="Backend API for an AI-powered story-to-video platform",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class StoryRequest(BaseModel):
    story: str


@app.get("/")
def root():
    return {
        "message": "VisionForge AI API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/storyboard")
def create_storyboard(request: StoryRequest):

    story = request.story.strip()

    if not story:
        return JSONResponse(
            status_code=400,
            content={
                "error": "Story cannot be empty."
            }
        )

    try:
        storyboard = generate_storyboard(story)

        return {
            "message": "AI storyboard generated successfully!",
            "story": story,
            "storyboard": storyboard
        }

    except RateLimitError:
        return JSONResponse(
            status_code=429,
            content={
                "error": "OpenAI API credits are exhausted. VisionForge is ready, but the AI generation service needs API credits."
            }
        )

    except Exception as error:
        print("Storyboard generation error:", error)

        return JSONResponse(
            status_code=500,
            content={
                "error": "Something went wrong while generating the storyboard."
            }
        )