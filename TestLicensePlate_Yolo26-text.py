# -*- coding: utf-8 -*-

"""
https://sodevelopment.medium.com/beyond-traditional-ocr-how-yolo26-is-changing-ai-powered-text-extraction-d062044fa524
https://docs.ultralytics.com/guides/ocr


Requirements
conda create -n yolo_env python=3.11 -y
conda activate yolo_env
pip install ultralytics onnxruntime

Google Gemini to avoid verbose 

"""


#dirname= "Test1"
dirname= "Test"

import time
Ini=time.time()

dirnameYolo="best.pt"

import cv2

import os
import re
   
 ########################################################################
def loadimagesRoboflow (dirname):
 #########################################################################
 # adapted from:
 #  https://www.aprendemachinelearning.com/clasificacion-de-imagenes-en-python/
 # by Alfonso Blanco García
 ########################################################################  
     imgpath = dirname + "\\"
     
     images = []
     Licenses=[]
    
     print("Reading imagenes from ",imgpath)
     NumImage=-2
     
     Cont=0
     for root, dirnames, filenames in os.walk(imgpath):
        
         NumImage=NumImage+1
         
         for filename in filenames:
             
             if re.search("\.(jpg|jpeg|png|bmp|tiff)$", filename):
                 
                 
                 filepath = os.path.join(root, filename)
                 License=filename[:len(filename)-4]
                 #if License != "PGMN112": continue
                 
                 image = cv2.imread(filepath)
                                
                           
                 images.append(image)
                 Licenses.append(License)
                 
                 Cont+=1
     
     return images, Licenses



###########################################################
# MAIN
##########################################################

imagesComplete, Licenses=loadimagesRoboflow(dirname)

print("Number of imagenes : " + str(len(imagesComplete)))

print("Number of   licenses : " + str(len(Licenses)))

TotHits=0
TotFailures=0



import logging
from ultralytics import solutions
from ultralytics.utils import LOGGER

# Silenciar los mensajes informativos de Ultralytics y PaddleOCR
LOGGER.setLevel(logging.ERROR)
logging.getLogger("ppocr").setLevel(logging.ERROR)

#with open( "LicenseResults.txt" ,"w") as  w:
for i in range (len(imagesComplete)):
      
        gray=imagesComplete[i]

       

        ocr = solutions.OCR(model=dirnameYolo, classes=[0], imgsz=640, verbose=False, show= False)  # the detector's training size
        
        result = ocr(gray)
        
        data=[text["text"] for text in result.texts]
        
        if len(data) == 0:
              print( " FAILURE " + Licenses[i] + " not recognized")
              TotFailures=TotFailures+1
              continue
        texto=data[len(data)-1]
        # El tercer argumento indica los caracteres a eliminar
        tabla = str.maketrans("", "", " '-+.·:")
        limpio = texto.translate(tabla)
        #print(limpio)
        if limpio==Licenses[i]:
              print("HIT "+ Licenses[i] + " recognized as " + limpio)
              TotHits=TotHits+1
        else:
              print("FAILURE " + Licenses[i] + " recognized as " + limpio)
              TotFailures=TotFailures+1
               
             
print("")           
print("Total Hits = " + str(TotHits ) + " from " + str(len(imagesComplete)) + " images readed")

print("")
