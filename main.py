from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

app = FastAPI()

# Cấu hình CORS để Frontend có thể gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
async def read_index():
    return FileResponse('index.html')

@app.post("/ai-consultant")
async def ai_consultant(req: ChatRequest):
    msg = req.message.lower()
    
    # Kịch bản tư vấn thông minh
    if "phòng sơn" in msg:
        return {"reply": "Với hệ thống phòng sơn, Vinasumo đề xuất quạt hút ly tâm 4kW kết hợp tháp lọc than hoạt tính. Anh cần tư vấn kích thước tháp lọc không ạ?"}
    if "báo giá" in msg or "giá" in msg:
        return {"reply": "Dạ, giá quạt phụ thuộc vào công suất motor và vật liệu. Anh vui lòng để lại số điện thoại hoặc gọi 0829483868 để nhận báo giá chi tiết trong 5 phút ạ!"}
    if "lắp xưởng" in msg or "diện tích" in msg:
        return {"reply": "Để tính số lượng quạt, anh lấy: (Thể tích xưởng x 45) / Lưu lượng quạt. Ví dụ xưởng 1000m2 thường dùng 4-6 quạt 1380. Anh muốn em tính toán cụ thể hơn không?"}
    
    return {"reply": "Chào anh! Em là kỹ sư ảo Vinasumo. Em có thể tư vấn thông số quạt hút vuông, máy làm mát hoặc hệ thống hút mùi sơn. Anh cần hỗ trợ mục nào ạ?"}
