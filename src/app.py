import eel
import os
from queue import Queue
from threading import Thread

class ChatBot:

    started = False
    userinputQueue = Queue()
    latest_frame = ""
    camera_running = False

    def isUserInput():
        return not ChatBot.userinputQueue.empty()

    def popUserInput():
        return ChatBot.userinputQueue.get()

    def setCameraFrame(frame_b64):
        ChatBot.latest_frame = frame_b64

    @eel.expose
    def getCameraFrame():
        return ChatBot.latest_frame

    @eel.expose
    def getCameraStatus():
        return ChatBot.camera_running

    @eel.expose
    def startCamera():
        import Gesture_Controller
        if not ChatBot.camera_running:
            Gesture_Controller.GestureController.gc_mode = 1
            gc = Gesture_Controller.GestureController()
            Thread(target=gc.start, daemon=True).start()
        return True

    @eel.expose
    def stopCamera():
        import Gesture_Controller
        Gesture_Controller.GestureController.gc_mode = 0
        ChatBot.camera_running = False
        ChatBot.latest_frame = ""
        return True

    def close_callback(route, websockets):
        # if not websockets:
        #     print('Bye!')
        exit()

    @eel.expose
    def getUserInput(msg):
        ChatBot.userinputQueue.put(msg)
        print(msg)
    
    def close():
        ChatBot.started = False
    
    def addUserMsg(msg):
        eel.addUserMsg(msg)
    
    def addAppMsg(msg):
        eel.addAppMsg(msg)

    def start():
        path = os.path.dirname(os.path.abspath(__file__))
        eel.init(path + r'\web', allowed_extensions=['.js', '.html'])
        try:
            eel.start('index.html', mode='chrome',
                                    host='localhost',
                                    port=27005,
                                    block=False,
                                    size=(350, 480),
                                    position=(10,100),
                                    disable_cache=True,
                                    close_callback=ChatBot.close_callback)
            ChatBot.started = True
            while ChatBot.started:
                try:
                    eel.sleep(10.0)
                except:
                    #main thread exited
                    break
        
        except:
            pass
