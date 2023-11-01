from pathlib import Path
import os
import pandas as pd
from langchain.prompts.prompt import PromptTemplate
from langchain.llms import GooglePalm
# from langchain.llms import openai
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
from dotenv import load_dotenv

load_dotenv()

PREDICT_CSV_FILE_PATH = Path(os.path.join(
    "artifacts", "application", "personal_data_obesity_level.csv"))

os.environ["GOOGLE_API_KEY"] = os.getenv('GOOGLE_API_KEY')  # type: ignore


class SU:
    def __init__(self):
        pass

    def get_data(self, data: dict):
        pass


class Normal_Weight:
    def __init__(self, data: dict, text=""):
        print("data in __init__: ", data)
        for k, v in data.items():
            print(f"self.{k} = {v}")
            v = v.strip() if isinstance(v, str) else v
            setattr(self, k, v)
        self.text = text

    @staticmethod
    def __check_scc(scc) -> str:
        if scc == "yes":
            return ', I control my calorie intake'
        return ''

    @staticmethod
    def __check_family_history_with_overweight(family_history_with_overweight) -> str:
        if family_history_with_overweight == "yes":
            return ', I have familial overweight history'
        return ''

    @staticmethod
    def __check_FAF(FAF) -> str:
        if float(FAF) <= 0:
            return ', I do not make physical activity'
        return f', I do around {FAF} days of physical activities a week'

    @staticmethod
    def __check_FAVC(FAVC) -> str:
        if FAVC == "yes":
            return ', I frequently consume high-calorie food'
        return ', I don\'t consume high-calorie food'

    @staticmethod
    def __check_CAEC(CAEC) -> str:
        if CAEC == "no":
            return " and I don't eat food between them"
        return f' and I {CAEC} eat food between them'

    def __Iterate_over_the_keys_in_data_dictionary(self):
        check_functions = {
            "FAF": self.__check_FAF,
            "SCC": self.__check_scc,
            "CAEC": self.__check_CAEC,
            "family_history_with_overweight": self.__check_family_history_with_overweight,
            "FAVC": self.__check_FAVC
        }
        for key in check_functions:
            # Check if the value is a tuple and update accordingly
            if isinstance(getattr(self, key), tuple):
                setattr(self, key, getattr(self, key)[0])
            # Apply the respective function to the data value
            setattr(self, key, check_functions[key](getattr(self, key)))

    # def convert_kg_cal(self, value, unit: str = None) -> float:  # type: ignore
    #     if unit == "kg":
    #         return value*7700
    #     elif unit == "cal":
    #         return value/7700
    #     else:
    #         raise ValueError("Unsupported unit")
    def __build_chain(self):
        llm = GooglePalm(temperature=0.8)
        rephraser = GooglePalm(temperature=0.6)

        prompt_template_advice = PromptTemplate(
            input_types={"data": dict},
            input_variables=["data"],
            template="advise me as doctor nutritionist based only on what i have provided u with and do never give me Diet Plan*, here is my data: am a {} ,{} years old, classified as {} with a BMI of {} {} {} {}, I eat {} meals a day {}, I {} consume alcohol and {} hours use tech daily, I use {} for transportation {}.".format(
                self.Gender, self.Age, self.output, self.BMI, self.FAF, self.family_history_with_overweight, self.FAVC, self.NCP, self.CAEC, self.CALC, self.TUE, self.MTRANS, self.SCC)  # type: ignore
        )
        prompt_template_rephraser = PromptTemplate(
            input_variables=["main_advice"],
            template="""make this message in coherent paragraph or paragraphs and more human like text:\n {main_advice} """
        )

        advice_chain = LLMChain(verbose=True, llm=llm,
                                prompt=prompt_template_advice, output_key="main_advice")
        rephrase_chain = LLMChain(verbose=True, llm=rephraser,
                                  prompt=prompt_template_rephraser, output_key="reformulated_advice")

        advice_rephrase_chain = SequentialChain(chains=[advice_chain, rephrase_chain],
                                                input_variables=["data"],
                                                output_variables=["main_advice", "reformulated_advice"])

        return advice_rephrase_chain

    @property
    def BMI(self):
        return self.Weight/(self.Height*self.Height)  # type: ignore

    def get_message(self):
        self.__Iterate_over_the_keys_in_data_dictionary()
        data = {
            'Gender': self.Gender,  # type: ignore
            'Age': self.Age,  # type: ignore
            'output': self.output,  # type: ignore
            'BMI': self.BMI,
            'FAF': self.FAF,  # type: ignore
            'family_history_with_overweight': self.family_history_with_overweight,  # type: ignore
            'FAVC': self.FAVC,  # type: ignore
            'NCP': self.NCP,  # type: ignore
            'CAEC': self.CAEC,  # type: ignore
            'CALC': self.CALC,  # type: ignore
            'TUE': self.TUE,  # type: ignore
            'MTRANS': self.MTRANS,  # type: ignore
            'SCC': self.SCC}  # type: ignore
        print("data:", data)
        advice_rephrase_chain = self.__build_chain()
        message = advice_rephrase_chain({"data": data})
        return message  # final_output


class Advisor:
    def __init__(self, predict_csv_file_path=PREDICT_CSV_FILE_PATH, text=""):
        data = pd.read_csv(predict_csv_file_path).to_dict(orient='records')[0]
        self.data = data
        self.text = text
        for k, v in data.items():
            v = v.strip() if isinstance(v, str) else v
            setattr(self, k, v)  # type: ignore

    def get_custom_class(self):
        pass  # type: ignore

    def get_advice(self, **kwargs):
        # output_class = self.get_custom_class()
        # print(self.data)
        output_class = Normal_Weight(self.data, self.text)
        # type: ignore
        return output_class.get_message()["reformulated_advice"]

        # return None
