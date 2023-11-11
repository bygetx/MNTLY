def SUGARadded():
    return "Sugars added in g"
def CHOCDFnet():
    return "Carbohydrates (net) in g"
def ENERC_KCAL():
    return "Energy in kcal"
def FAT():
    return "Fat in g"
def FASAT():
    return "Saturated in g"
def FATRN():
    return "Trans in g"
def FAMS():
    return "Monounsaturated in g"
def FAPU():
    return "Polyunsaturated in g"
def CHOCDF():
    return "Carbs in g"
def FIBTG():
    return "Fiber in g"
def SUGAR():
    return "Sugars in g"
def PROCNT():
    return "Protein in g"
def CHOLE():
    return "Cholesterol in mg"
def NA():
    return "Sodium in mg"
def CA():
    return "Calcium in mg"
def MG():
    return "Magnesium in mg"
def K():
    return "Potassium in mg"
def FE():
    return "Iron in mg"
def ZN():
    return "Zinc in mg"
def P():
    return "Phosphorus in mg"
def VITA_RAE():
    return "Vitamin A in μg"
def VITC():
    return "Vitamin C in mg"
def THIA():
    return "Thiamin (B1) in mg"
def RIBF():
    return "Riboflavin (B2) in mg"
def NIA():
    return "Niacin (B3) in mg"
def VITB6A():
    return "Vitamin B6 in mg"
def FOLDFE():
    return "Folate equivalent (total) in μg"
def FOLFD():
    return "Folate (food) in μg"
def FOLAC():
    return "Folic acid in μg"
def VITB12():
    return "Vitamin B12 in μg"
def VITD():
    return "Vitamin D in μg"
def TOCPHA():
    return "Vitamin E in mg"
def VITK1():
    return "vitamin K in μg"
def WATER():
    return "water in g"
def default():
    print("found an intruder")
    raise Exception
switcher = {"ENERC_KCAL": ENERC_KCAL,
            "WATER": WATER,
            "VITK1": VITK1,
            "TOCPHA": TOCPHA,
            "VITD": VITD,
            "VITB12": VITB12,
            "FOLAC": FOLAC,
            "FOLFD": FOLFD,
            "FOLDFE": FOLDFE,
            "VITB6A": VITB6A,
            "NIA": NIA,
            "RIBF": RIBF,
            "THIA": THIA,
            "VITC": VITC,
            "VITA_RAE": VITA_RAE,
            "P": P,
            "ZN": ZN,
            "FE": FE,
            "K": K,
            "MG": MG,
            "CA": CA,
            "NA": NA,
            "CHOLE": CHOLE,
            "PROCNT": PROCNT,
            "SUGAR": SUGAR,
            "FIBTG": FIBTG,
            "CHOCDF": CHOCDF,
            "FAPU": FAPU,
            "FAMS": FAMS,
            "FATRN": FATRN,
            "FASAT": FASAT,
            "FAT": FAT,
            "CHOCDF.net" : CHOCDFnet,
            "SUGAR.added" : SUGARadded
            }
def switch(key):
    return switcher.get(key, default)()