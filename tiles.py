import cv2
import numpy as np

def merge_tiles(imgs,w,h):
    ih,iw=imgs[0].shape[:2]
    imgs=np.stack(imgs).reshape(w,h,ih,iw,-1)
    imgs=np.swapaxes(imgs, 2, 3)    # w,h,iw,ih
    imgs=np.swapaxes(imgs, 1, 2)    # w,iw,h,ih
    imgs=imgs.reshape(w*iw,h*ih,-1) # w*iw,h*ih
    imgs=np.swapaxes(imgs, 0, 1)    # h*ih,w*iw
    return imgs

def init_draw(plys,bbox,image_size,draw_lr=False):
    x_min, y_min, x_max, y_max=bbox
    scale=image_size/(x_max-x_min)
    ori=np.array([[[x_min,y_min]]])
    V=[((item-ori)*scale).astype(np.int32) for item in plys if draw_lr or len(item)>=3]
    gray_img = np.zeros((image_size,image_size), dtype=np.uint8)
    return gray_img,V

def image_polys(plys,bbox,image_size=128)->np.ndarray:
    gray_img,V=init_draw(plys,bbox,image_size)
    cv2.fillPoly(gray_img, V, color=255, lineType=cv2.LINE_AA)
    return  np.flip(gray_img,axis=0)

def image_lines(plys,bbox,image_size=128)->np.ndarray:
    gray_img,V=init_draw(plys,bbox,image_size,True)
    cv2.polylines(gray_img, V, False , color=255, thickness=4, lineType=cv2.LINE_AA)
    return  np.flip(gray_img,axis=0)