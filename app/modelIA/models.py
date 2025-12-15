from fast_alpr import ALPR

def model_get_placas():
    # Initialize the ALPR
    alpr = ALPR(
        detector_model="yolo-v9-t-384-license-plate-end2end",
        ocr_model="global-plates-mobile-vit-v2-model",
    )
    return alpr


if __name__=='__main__':
    model_get_placas()