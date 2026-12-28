from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List

conf = ConnectionConfig(
    MAIL_USERNAME = "jayshreekumari90@gmail.com",
    MAIL_PASSWORD = "rsdt spqt hyik khxq",
    MAIL_FROM = "jayshreekumari90@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Techsimplus Learning",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

async def send_email(emails: List[str]):
    html = """<p>Hi, thanks for your registration</p> """

    message = MessageSchema(
        subject="Registration confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    #return JSONResponse(status_code=200, content={"message": "email has been sent"})
    #return {"msg" : "Mail has been sent"}
    print({"msg" : "Mail has been sent"})