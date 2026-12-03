import sys
sys.path.append('../src')
import cv2 as cv
import pickle
from pypylon import pylon
import cv2
import numpy as np

# CAMERA_IP_CDA = "10.1.1.57"


# Get's the current camera image
def gather_camera_image(CAMERA_IP : str , target_exposure : int = 610382):
    try:
        info = pylon.DeviceInfo()
        info.SetPropertyValue('IpAddress', CAMERA_IP)

        #print("info", info)

        tl_factory = pylon.TlFactory.GetInstance()
        camera = pylon.InstantCamera(tl_factory.CreateFirstDevice(info))
        camera.Open()
        #print(f"Connected to camera at {CAMERA_IP}")

        # modififcation of exposure
        if hasattr(camera, 'ExposureAuto'):
            camera.ExposureAuto.SetValue('Off')
        
        # exposure is in microseconds
        # target_exposure = 10000
        # the below value seemed to be the sweet spot for the camera exposure, please change if you find a better
        
        if hasattr(camera, 'ExposureTime'):
            target_exposure = max(camera.ExposureTime.Min, min(target_exposure, camera.ExposureTime.Max))
            camera.ExposureTime.SetValue(target_exposure)
            print(f"Exposure set to: {camera.ExposureTime.GetValue()} µs")
        # for older GigE models
        elif hasattr(camera, 'ExposureTimeAbs'):  
            target_exposure = max(camera.ExposureTimeAbs.Min, min(target_exposure, camera.ExposureTimeAbs.Max))
            camera.ExposureTimeAbs.SetValue(target_exposure)
            print(f"Exposure set to: {camera.ExposureTimeAbs.GetValue()} µs")

    except Exception as e:
        print(f"Error: {e}")
        return

    # live stream start
    camera.StartGrabbing(pylon.GrabStrategy_LatestImageOnly)
    converter = pylon.ImageFormatConverter()
    converter.OutputPixelFormat = pylon.PixelType_BGR8packed
    img = [None]
    while camera.IsGrabbing():
        grabResult = camera.RetrieveResult(5000, pylon.TimeoutHandling_ThrowException)
        while not grabResult.GrabSucceeded():
            grabResult = camera.RetrieveResult(5000, pylon.TimeoutHandling_ThrowException)
        image = converter.Convert(grabResult)
        img[0] = image.GetArray()
        grabResult.Release()
        camera.StopGrabbing()
        camera.Close()
        return img[0]





