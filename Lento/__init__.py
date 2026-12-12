import time

def lento(text, v=0.0328272):

    for i in text:
        print(i,end="",flush=True)
        time.sleep(v)
