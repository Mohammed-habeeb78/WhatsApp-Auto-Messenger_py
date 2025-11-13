import pywhatkit

def automatic_msg(number,msg,hour,minute):
    try:
        pywhatkit.sendwhatmsg(number,msg,hour,minute)
        print("Message scheduled successfully")
    except Exception as e:
        print("OOPs:",e)
    
