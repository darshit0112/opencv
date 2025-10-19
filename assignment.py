import cv2

user = input("Enter your location to save your image: ")

image = cv2.imread("D:\DS\OpenCv\yellow-green-m4.jpg")

grayImage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

print("1. Show The Image \n 2. Show The Gray Scale Image \n 3. Save The image")
choice =  int(input("choice :"))

match choice:
    case 1 :
        cv2.imshow("Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    case 2 :
        cv2.imshow("Gray Scale Image", grayImage)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    case 3 : 
        saving_input = input("Enter the name to save the image: ")
        cv2.imwrite(f"{saving_input}.jpg", image)
    case _ :
        print("Invalid Choice")