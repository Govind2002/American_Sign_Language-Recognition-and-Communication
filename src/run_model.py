import cv2
import mediapipe as mp 
import time
import csv
import numpy as np

from tensorflow.keras.models import load_model

class handDetector():
    def __init__(self,mode=False,maxHands=2,model_complexity=1,detectionCon=0.5,trackCon=0.5): 
        self.mode = mode
        self.maxHands= maxHands
        self.model_complexity=model_complexity
        self.detectionCon= detectionCon
        self.trackCon=trackCon

        self.mpHands = mp.solutions.hands
        self.hands=self.mpHands.Hands(self.mode, self.maxHands, self.model_complexity,self.detectionCon,self.trackCon)
        self.mpDraw=mp.solutions.drawing_utils

    def findHands(self, img, draw=True):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        # print(results.multi_hand_landmarks)

        if self.results.multi_hand_landmarks: 
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(img, handLms, self.mpHands.HAND_CONNECTIONS)

                    
        return img

    def findPosition(self,img, handNo=0, draw=True):

        lmList=[]
        if self.results.multi_hand_landmarks: 
            myHand= self.results.multi_hand_landmarks[handNo]

            for id, lm in enumerate(myHand.landmark):
                # print(id,lm)
                h, w, c = img.shape
                cx, cy = int(lm.x*w), int(lm.y*h) #Convert landmark in pixels
                # print(id, cx, cy)
                #lmList.append(id)
                lmList.append(cx)
                lmList.append(cy)
                # if draw: 
                #cv2.circle(img, (cx,cy),25,(255,0,255),cv2.FILLED)

        return lmList

def main(): 

    pTime = 0 
    cTime = 0
    cap = cv2.VideoCapture(0) 
    detector = handDetector()

    # file = open('dataset.csv', 'w', newline="")
    # file_csv = csv.writer(file)
    file_path = "c:\\Users\\91859\\Desktop\\GECB\\ML project\\vinayak\\"

    while True:  
        success, img = cap.read()
        img= detector.findHands(img)
        lmList= detector.findPosition(img)
        # if len(lmList) !=0:
        #     print(lmList[4])

        cTime = time.time()
        fps = 1/(cTime-pTime) 
        pTime = cTime

        cv2.putText(img,str(int(fps)), (10,70), cv2.FONT_HERSHEY_PLAIN,3,(255,0,255), 3)

        cv2.imshow("Image", img)

        ############Prediction##########################
        # print(np.array(lmList))
        if (len(lmList) != 0):
            model = load_model('model_1.h5')
            prediction = model.predict(np.array(lmList).reshape(-1, 42))
            print(prediction)
        ################################################

        ###################################  READ and store the data as csv
        key = cv2.waitKey(1)%256

        # print(key)
        key_id=-1
        if (key == 27):    # Close the program if escape is pressed
            break
        # elif (key != 255 or key == 32):
        #     if key != 32: key_id = key-97
        #     else: key_id = 26
        #     if len(lmList) != 0:
        #         lmLst = np.array(lmList).reshape(42)
        #         print(lmLst)

        #         with open(file_path+'dataset.csv', 'a', newline='') as f:
        #             writer = csv.writer(f, delimiter=',', quotechar='"')
        #             writer.writerow([key_id]+lmList)
        #         print('hi')




if __name__ == "__main__": 
    main()