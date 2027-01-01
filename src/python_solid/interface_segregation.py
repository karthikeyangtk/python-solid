# Pattern: Adapter, Facade, role-based interfaces

# Intention or meaning: Clients should not be forced to depend on interfaces 
# they do not use.
# If we have a class that implements multiple interfaces,
# we should split them into smaller, more focused interfaces.

# many small interfaces are better than one big one.

# problem: If we have a class that implements multiple interfaces,
# and we want to add a new method to one of the interfaces,

# we will have to modify the class that implements the interface,
# even if the class does not need the new method.

from fastapi import APIRouter
router = APIRouter()

class EmailService:
    def send(self, to: str, msg: str) -> None:
        print(f"Sending email to {to} with message: {msg}")
        
class SMSService:
    def send(self, to: str, msg: str) -> None:
        print(f"Sending SMS to {to} with message: {msg}")
        
class OtpService:
    def __init__(self, sms_service: SMSService):
        self.sms_service = sms_service
        
    def send_otp(self, to: str, msg: str) -> None:
        self.sms_service.send(to, msg)
        
@router.post("/send_otp/{to}/{msg}")
def send_otp(to: str, msg: str):
    sms_service = SMSService()
    otp_service = OtpService(sms_service)
    otp_service.send_otp(to, msg)
    return {"message": f"OTP sent to {to} with message: {msg}"}