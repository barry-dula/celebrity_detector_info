from fastapi import APIRouter, UploadFile, File, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Optional
import base64

from app.utils.image_handler import process_image
from app.utils.celebrity_detector import CelebrityDetector
from app.utils.qa_engine import QAEngine

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Initialize services as singletons
celebrity_detector = CelebrityDetector()
qa_engine = QAEngine()


@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Render the main page."""
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "player_info": "",
            "result_img_data": "",
            "user_question": "",
            "answer": ""
        }
    )


@router.post("/", response_class=HTMLResponse)
async def handle_post(
    request: Request,
    image: Optional[UploadFile] = File(None),
    question: Optional[str] = Form(None),
    player_name: Optional[str] = Form(None),
    player_info: Optional[str] = Form(None),
    result_img_data: Optional[str] = Form(None)
):
    """Handle image upload and Q&A requests."""

    # Debug incoming form data
    print(f"=== POST Request Debug ===")
    print(f"image: {image.filename if image else None}")
    print(f"question: {question}")
    print(f"player_name: '{player_name}'")
    print(f"player_info length: {len(player_info) if player_info else 0}")
    print(f"result_img_data length: {len(result_img_data) if result_img_data else 0}")

    # Debug player_info content if we have a question but no player_name
    if question and not player_name and player_info:
        print("--- player_info content (first 500 chars) ---")
        print(player_info[:500])
        print("--- End of player_info ---")

    context = {
        "request": request,
        "player_info": player_info or "",
        "result_img_data": result_img_data or "",
        "user_question": question or "",
        "answer": ""
    }

    # Handle image upload and celebrity detection
    if image and image.filename:
        print(f"Processing image: {image.filename}")
        img_bytes = await image.read()
        processed_bytes, face_box = process_image(img_bytes)

        if face_box is not None:
            print(f"Face detected at: {face_box}")
            detected_info, detected_name = celebrity_detector.identify(processed_bytes)
            print(f"Detection result: {detected_name}")
            print(f"Full info length: {len(detected_info)} chars")

            context.update({
                "player_info": detected_info,
                "result_img_data": base64.b64encode(processed_bytes).decode()
            })
        else:
            print("No face detected in image")
            context.update({
                "player_info": "No face detected. Please try another image.",
                "result_img_data": base64.b64encode(processed_bytes).decode()
            })

    # Handle Q&A about celebrity
    elif question:
        # Extract celebrity name if not provided by form
        celebrity_name = player_name.strip() if player_name else ""

        # Fallback: extract from player_info on server side
        if not celebrity_name and player_info:
            print("Attempting server-side name extraction...")
            for line in player_info.splitlines():
                if "**Full Name**" in line:
                    parts = line.split(":", 1)
                    if len(parts) > 1:
                        celebrity_name = parts[1].strip()
                        print(f"Extracted name: '{celebrity_name}'")
                        break

        if celebrity_name:
            print(f"Q&A Request - Celebrity: '{celebrity_name}', Question: '{question}'")
            answer = qa_engine.ask_about_celebrity(celebrity_name, question)
            print(f"Answer length: {len(answer)} chars")
            context["answer"] = answer
        else:
            print(f"⚠️ Q&A skipped - Could not extract celebrity name from player_info")
            context["answer"] = "Error: Could not identify the celebrity. Please try uploading the image again."

    print(f"Final context - has player_info: {bool(context['player_info'])}, has image: {bool(context['result_img_data'])}, has answer: {bool(context['answer'])}")
    return templates.TemplateResponse("index.html", context)
