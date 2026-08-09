import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class AIService:

    def __init__(self):

        self.category_model = self.create_category_model()
        self.priority_model = self.create_priority_model()


    # =====================================================
    # TEXT PREPROCESSING
    # =====================================================

    def preprocess(self, text):

        text = text.lower()

        text = re.sub(
            r"[^\w\s]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.strip()


    # =====================================================
    # CATEGORY AI MODEL
    # =====================================================

    def create_category_model(self):

        texts = [

            # Water
            "water pipe is leaking",
            "large water leakage",
            "water supply pipe broken",
            "water is flooding the street",

            # Drainage
            "drain is blocked",
            "sewage is overflowing",
            "drainage problem",
            "sewer water on road",

            # Waste
            "garbage bin is overflowing",
            "trash is everywhere",
            "garbage has not been collected",
            "waste is lying on street",

            # Road
            "road is broken",
            "large pothole in road",
            "street pavement is damaged",
            "deep hole in road",

            # Electricity
            "electric wire is hanging",
            "electricity pole is damaged",
            "power line is broken",
            "electric cable has fallen",

            # Streetlight
            "street light is broken",
            "streetlight is not working",
            "road is dark at night",
            "lamp post light is broken",

            # Safety
            "unsafe open manhole",
            "dangerous public area",
            "fallen tree blocking road",
            "public safety problem",

            # Other
            "public park needs repair",
            "bus stop needs maintenance",
            "public facility is damaged",
            "municipal property needs repair"
        ]


        labels = [

            "Water",
            "Water",
            "Water",
            "Water",

            "Drainage",
            "Drainage",
            "Drainage",
            "Drainage",

            "Waste",
            "Waste",
            "Waste",
            "Waste",

            "Road",
            "Road",
            "Road",
            "Road",

            "Electricity",
            "Electricity",
            "Electricity",
            "Electricity",

            "Streetlight",
            "Streetlight",
            "Streetlight",
            "Streetlight",

            "Safety",
            "Safety",
            "Safety",
            "Safety",

            "Other",
            "Other",
            "Other",
            "Other"
        ]


        model = Pipeline(
            steps=[

                (
                    "tfidf",
                    TfidfVectorizer(
                        ngram_range=(1, 2)
                    )
                ),

                (
                    "classifier",
                    LogisticRegression(
                        max_iter=2000
                    )
                )
            ]
        )


        model.fit(
            texts,
            labels
        )

        return model


    # =====================================================
    # PRIORITY AI MODEL
    # =====================================================

    def create_priority_model(self):

        texts = [

            # Low
            "small pothole on quiet road",
            "minor road crack",
            "one streetlight needs maintenance",

            # Medium
            "garbage not collected for two days",
            "small water leak",
            "drain partially blocked",

            # High
            "deep pothole causing accidents",
            "large garbage pile blocking road",
            "water pipe burst near houses",
            "street is completely dark",

            # Critical
            "large water leak flooding main road",
            "live electric wire exposed",
            "transformer is sparking",
            "open manhole causing immediate danger",
            "major sewage flood blocking traffic"
        ]


        labels = [

            "Low",
            "Low",
            "Low",

            "Medium",
            "Medium",
            "Medium",

            "High",
            "High",
            "High",
            "High",

            "Critical",
            "Critical",
            "Critical",
            "Critical",
            "Critical"
        ]


        model = Pipeline(
            steps=[

                (
                    "tfidf",
                    TfidfVectorizer(
                        ngram_range=(1, 2)
                    )
                ),

                (
                    "classifier",
                    LogisticRegression(
                        max_iter=2000
                    )
                )
            ]
        )


        model.fit(
            texts,
            labels
        )

        return model


    # =====================================================
    # MAIN AI ANALYSIS
    # =====================================================

    def analyze(self, text):

        cleaned_text = self.preprocess(
            text
        )


        # -----------------------------
        # CATEGORY PREDICTION
        # -----------------------------

        probabilities = (
            self.category_model.predict_proba(
                [cleaned_text]
            )[0]
        )


        classes = (
            self.category_model.classes_
        )


        best_index = probabilities.argmax()


        category = classes[
            best_index
        ]


        confidence = float(
            probabilities[
                best_index
            ]
        )


        # -----------------------------
        # PRIORITY PREDICTION
        # -----------------------------

        priority = (
            self.priority_model.predict(
                [cleaned_text]
            )[0]
        )


        # -----------------------------
        # DEPARTMENT
        # -----------------------------

        departments = {

            "Water":
                "Water & Sanitation Department",

            "Drainage":
                "Drainage Department",

            "Waste":
                "Waste Management Department",

            "Road":
                "Roads & Infrastructure Department",

            "Electricity":
                "Electricity Department",

            "Streetlight":
                "Electrical & Streetlight Department",

            "Safety":
                "Public Safety Department",

            "Other":
                "General Services"
        }


        department = departments.get(
            category,
            "General Services"
        )


        # -----------------------------
        # SUMMARY
        # -----------------------------

        summary = (

            f"{category} civic problem "
            f"detected with {priority} priority. "
            f"The responsible service team should "
            f"inspect the reported location and "
            f"take appropriate action."
        )


        return {

            "category": category,

            "priority": priority,

            "confidence": confidence,

            "department": department,

            "summary": summary
        }