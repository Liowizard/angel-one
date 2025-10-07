import os

from logzero import logger
from SmartApi.smartWebSocketV2 import SmartWebSocketV2

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass

AUTH_TOKEN = os.getenv("AUTH_TOKEN")
API_KEY = os.getenv("SMARTAPI_API_KEY") or "CHANGE_ME"
CLIENT_CODE = os.getenv("SMARTAPI_CLIENT_CODE") or "CHANGE_ME"
FEED_TOKEN = os.getenv("FEED_TOKEN")
correlation_id = os.getenv("CORRELATION_ID") or "abc123"
action = 1
mode = 1

token_list = [{"exchangeType": 1, "tokens": ["3045"]}]
token_list1 = [{"action": 0, "exchangeType": 1, "tokens": ["26009"]}]

sws = SmartWebSocketV2(AUTH_TOKEN, API_KEY, CLIENT_CODE, FEED_TOKEN)


def on_data(wsapp, message):
    logger.info("Ticks: {}".format(message))
    # close_connection()


def on_open(wsapp):
    logger.info("on open")
    sws.subscribe(correlation_id, mode, token_list)
    # sws.unsubscribe(correlation_id, mode, token_list1)


def on_error(wsapp, error):
    logger.error(error)


def on_close(wsapp):
    logger.info("Close")


def close_connection():
    sws.close_connection()


# Assign the callbacks.
sws.on_open = on_open
sws.on_data = on_data
sws.on_error = on_error
sws.on_close = on_close

sws.connect()
####### Websocket V2 sample code ENDS Here #######

########################### SmartWebSocket OrderUpdate Sample Code Start Here ###########################
from SmartApi.smartWebSocketOrderUpdate import SmartWebSocketOrderUpdate

client = SmartWebSocketOrderUpdate(AUTH_TOKEN, API_KEY, CLIENT_CODE, FEED_TOKEN)
client.connect()
########################### SmartWebSocket OrderUpdate Sample Code End Here ###########################
