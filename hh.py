import cv2
import numpy as np
def apply_colour_filter(image, filter_type):

    filtered_image = np.copy(image)

    if filter_type == 'original':
        filtered_image = image
    elif filter_type == 'green':
      
        filtered_image[:, :, 2] = 0 
        filtered_image[:, :, 0] = 0  
    elif filter_type == 'blue':
    
        filtered_image[:, :, 2] = 0  
        filtered_image[:, :, 1] = 0 
    
    elif filter_type == 'red':
        filtered_image[:, :, 1] = 0 
        filtered_image[:, :, 0] = 0 
    elif filter_type == 'increase_red':
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)
    elif filter_type == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0] , 50)
    return filtered_image
image_path = 'me.png'
image = cv2.imread(image_path)
if image is None:
    print("Error: Could not read the image.")
else:
    image = cv2.resize(image,(1200,800))
    filter_type = 'original'
    print("press the keys to apply filters:")
    print("o: Original")
    print("g: Green")
    print("b: Blue")
    print("r: Red")
    print("u: Increase Red")
    print("d: Decrease Red")
    print("q: Quit")
    while True:
        filtered_image = apply_colour_filter(image, filter_type)
        cv2.imshow("filtered_image", filtered_image)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('o'):
            filter_type = 'original'
        elif key == ord('g'):
            filter_type = 'green'
        elif key == ord('b'):
            filter_type = 'blue'
        elif key == ord('r'):
             filter_type = 'red'
        elif key == ord('i'):
            filter_type = 'increase_red'
        elif key == ord('d'):
             filter_type = 'decrease_blue'
        elif key == ord('q'):
            print("Exiting the program.")
            break
    else:
        print("invalid key")
cv2.destroyAllWindows()