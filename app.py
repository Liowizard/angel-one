# package import statement
import os

import pyotp
from logzero import logger
from SmartApi import SmartConnect  # or from SmartApi.smartConnect import SmartConnect

# Optional: load .env if available
try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass

# ---- Read from ENV (fallbacks allowed but don't keep real creds in code) ----
api_key = os.getenv("SMARTAPI_API_KEY") or "CHANGE_ME"
username = os.getenv("SMARTAPI_CLIENT_CODE") or "CHANGE_ME"
pwd = os.getenv("SMARTAPI_PASSWORD") or "CHANGE_ME"
totp_secret = os.getenv("SMARTAPI_TOTP_SECRET") or "CHANGE_ME"

smartApi = SmartConnect(api_key)

# ---- TOTP generation ----
try:
    totp = pyotp.TOTP(totp_secret).now()
    print("totp", totp)  # avoid logging full secret
except Exception:
    logger.error("Invalid Token: The provided TOTP secret is not valid.")
    raise

correlation_id = "abcde"

# ---- Login ----
data = smartApi.generateSession(username, pwd, totp)
print(
    "data", {"status": data.get("status"), "message": data.get("message")}
)  # don't print tokens

if not data.get("status"):
    logger.error(data)
else:
    # tokens
    authToken = data["data"]["jwtToken"]  # DO NOT print
    refreshToken = data["data"]["refreshToken"]  # DO NOT print

    print("authToken", authToken)  # avoid logging full token
    print("refreshToken", refreshToken)  # avoid logging full token

    # feed token
    feedToken = smartApi.getfeedToken()  # DO NOT print

    # profile
    res = smartApi.getProfile(refreshToken)
    smartApi.generateToken(refreshToken)
    exchanges = (res.get("data") or {}).get("exchanges")
    print(exchanges)

    # Historic api
    try:
        historicParam = {
            "exchange": "NSE",
            "symboltoken": "3045",
            "interval": "ONE_HOUR",
            "fromdate": "2023-09-06 11:15",
            "todate": "2023-09-06 12:00",
        }
        lists = smartApi.getCandleData(historicParam)
        print(lists)
    except Exception as e:
        logger.exception(f"Historic Api failed: {e}")
