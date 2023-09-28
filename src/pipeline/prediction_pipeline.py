from src.config.configuration import ConfigurationManager
from src.components.transform_model_obesity import CustomTransformer, Transform_Model_Obesity
import pandas as pd


class PredictPipeline:
    def __init__(self):
        self.config = ConfigurationManager().get_Transform_Model_ObesityConfig()

    def predict(self, data):
        series = pd.DataFrame(data, index=[0])
        names = ["Automobile", "Bike", "Motorbike",
                 "Public_Transportation", "Walking"]
        for name in names:
            series[name] = series['MTRANS'] == name
        series.drop(["MTRANS"], axis=1, inplace=True)
        custom_transformer = Transform_Model_Obesity(self.config)
        res = custom_transformer.predicting(series)
        obesity_mapping = {'Insufficient_Weight': 0, 'Normal_Weight': 1, 'Overweight_Level_I': 2,
                           'Overweight_Level_II': 3, 'Obesity_Type_I': 4,  'Obesity_Type_II': 5, 'Obesity_Type_III': 6}
        # Use the code to retrieve the corresponding obesity category
        output = list(obesity_mapping.keys())[int(res[0])]
        return output


"""
        tokenizer = AutoTokenizer.from_pretrained(self.config.tokenizer_path)
        gen_kwargs = {"length_penalty" : 0.8 , "num_beams" : 8 , "max_length" : 128}

        pipe = pipeline("summarization" , model = self.config.model_path , tokenizer = tokenizer)

        print("dialogue : ")
        print(text)

        output = pipe(text , **gen_kwargs)[0]["summary_text"]


        print("\nmodel summary:")
        print(output)
        
        return output"""
