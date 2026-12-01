# LicensePlate_Yolo26-text
License plate recognition test using Yolo26-text

INSTALLATION:

Once the project dataset has been downloaded and the .zip files extracted:

Since the project requires Python 3.11 and the latest version of Ultralytics (as of 11/30/2026), it is advisable to create a new environment to avoid incompatibilities with other installed software:

conda create -n yolo_env python=3.11 -y

conda activate yolo_env

If using Anaconda, you can create the environment via the Anaconda graphical interface, selecting Python 3.11 or higher.

The `best.pt` model used for recognizing car license plates was obtained from this project: https://github.com/ablanco1950/LicensePlate_Yolov8_Filters_PaddleOCR

Install the latest versions of Ultralytics and ONNX Runtime:

pip install ultralytics onnxruntime

TEST

python TestLicensePlate_Yolo26-text.py

The console will display a list of correctly detected license plates, as well as any failures:

Reading images from Test\

Number of images: 25

Number of licenses: 25

Downloading https://github.com/ultralytics/assets/releases/download/v8.4.0…: 100% ━━━━━━━━━━━━ 73.1MB 20.4MB/s 3.6s

HIT 01CC1A0001 recognized as 01CC1A0001

HIT 067RAF recognized as 067RAF

FAILURE 12682011 recognized as 126

HIT 172TMJ recognized as 172TMJ

HIT 8544 recognized as 8544

HIT BAD231 recognized as BAD231

FAILURE BMW recognized as MWB

HIT CRAIG recognized as CRAIG

FAILURE DRUNK recognized as CORUNK

HIT EWWPOOP recognized as EWWPOOP

HIT G526JHD recognized as G526JHD

FAILURE HR26BC55I4 recognized as HR26BC5514

HIT KA03MG2784 recognized as KA03MG2784

HIT LR33TEE recognized as LR33TEE

HIT MH12NE8922 recognized as MH12NE8922

FAILURE MH149239GN recognized as H9239

FAILURE MH14LC35B7 recognized as MH14EC3687

FAILURE MH20EE7596 recognized as MH20E796

HIT OX65AWD recognized as OX65AWD

HIT P3RVP recognized as P3RVP

HIT PETES recognized as PETES

HIT RK977AF recognized as RK977AF 

FAILURE SGQ51JU not recognized

HIT SKIPGAS recognized as SKIPGAS

FAILURE VIPER recognized as VIPERDPER


Total Hits = 16 from 25 images read

By changing the assignment of line 19 of the program, you can try any folder of car images, although the images must be named with the license plate of the car they represent.

Excel sheet ComparisonYolo26-textWithDOUBANGOAndHuggingFace.xls is attached with the results of the comparison with other systems



REFERENCES

https://sodevelopment.medium.com/beyond-traditional-ocr-how-yolo26-is-changing-ai-powered-text-extraction-d062044fa524

https://docs.ultralytics.com/guides/ocr

Queries to Google Gemini to remove the ocr verbose in solutions
