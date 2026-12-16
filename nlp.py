import pandas as pd
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------------------------------
# 1. PROJECT PATHS
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "Data"


# -------------------------------------------------
# 2. LOAD DATASETS
# -------------------------------------------------

def read_csv_file(filename):
    """Load a CSV file from the Data folder with a clear error."""
    path = DATA_DIR / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Required dataset not found: {path}\n"
            f"Please check that {filename} is inside the Data folder."
        )

    return pd.read_csv(path).fillna("")


fees_df = read_csv_file("collegefeesstructure_dataset.csv")
courses_df = read_csv_file("courses.csv")
admission_df = read_csv_file("admission_documents.csv")
college_df = read_csv_file("college_info.csv")
facilities_df = read_csv_file("facilities.csv")
current_fees_df = read_csv_file("fees_2026_27.csv")


# -------------------------------------------------
# 3. TEXT PREPROCESSING
# -------------------------------------------------

def preprocess_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z0-9₹\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def make_record(question, answer, source):
    return {
        "question": str(question),
        "answer": str(answer),
        "source": str(source)
    }


# All searchable question-answer records go here.
records = []


# -------------------------------------------------
# 4. EXISTING FEE QUESTION DATASET
# -------------------------------------------------

for _, row in fees_df.iterrows():
    records.append(
        make_record(row["question"], row["answer"], row["source"])
    )


# -------------------------------------------------
# 5. COURSES DATASET
# -------------------------------------------------

course_names = courses_df["course_name"].astype(str).tolist()

undergraduate_courses = courses_df[
    courses_df["level"].str.contains("Undergraduate", case=False, na=False)
]

postgraduate_courses = courses_df[
    courses_df["level"].str.contains("Postgraduate", case=False, na=False)
]

all_courses_answer = "The courses listed in the college dataset are:\n" + "\n".join(
    f"• {name} ({level}, {duration})"
    for name, level, duration in zip(
        courses_df["course_name"],
        courses_df["level"],
        courses_df["duration"]
    )
)

records.append(make_record(
    "What courses are available in the college? List all courses.",
    all_courses_answer,
    "courses.csv"
))

if not undergraduate_courses.empty:
    answer = "Undergraduate courses listed in the dataset:\n" + "\n".join(
        f"• {row.course_name} — {row.duration}"
        for row in undergraduate_courses.itertuples()
    )
    records.append(make_record(
        "What undergraduate courses are available? What BTech engineering branches are offered?",
        answer,
        "courses.csv"
    ))

if not postgraduate_courses.empty:
    answer = "Postgraduate courses listed in the dataset:\n" + "\n".join(
        f"• {row.course_name} — {row.duration}"
        for row in postgraduate_courses.itertuples()
    )
    records.append(make_record(
        "What postgraduate courses are available? Tell me about PG courses including MCA MBA and MTech.",
        answer,
        "courses.csv"
    ))

for _, row in courses_df.iterrows():
    course = row["course_name"]
    level = row["level"]
    duration = row["duration"]
    notes = row["notes"]

    answer = (
        f"{course} is listed as a {level} program. "
        f"Duration: {duration}. {notes}"
    )

    records.append(make_record(
        f"Tell me about {course}. What is the duration and level of {course}?",
        answer,
        row["source_url"]
    ))


# -------------------------------------------------
# 6. ADMISSION DOCUMENTS DATASET
# -------------------------------------------------

common_docs = admission_df[
    admission_df["applicable_to"].str.contains("Common", case=False, na=False)
]

if not common_docs.empty:
    answer = (
        "The common documents listed for UG/PG admission for 2026-27 are:\n"
        + "\n".join(f"• {item}" for item in common_docs["document_or_requirement"])
    )
    records.append(make_record(
        "What documents are required for admission? Which documents are common for UG and PG admission?",
        answer,
        "admission_documents.csv"
    ))

for group in admission_df["applicable_to"].drop_duplicates():
    group_rows = admission_df[admission_df["applicable_to"] == group]
    answer = (
        f"Requirements for {group}:\n"
        + "\n".join(f"• {item}" for item in group_rows["document_or_requirement"])
    )
    records.append(make_record(
        f"What documents are required for {group}? Tell me admission requirements for {group}.",
        answer,
        "admission_documents.csv"
    ))

for _, row in admission_df.iterrows():
    records.append(make_record(
        f"Tell me about this admission document: {row['document_or_requirement']} "
        f"Who does it apply to?",
        f"{row['document_or_requirement']}. Applicable to: {row['applicable_to']}. "
        f"Academic year: {row['academic_year']}.",
        row["source_url"]
    ))


# -------------------------------------------------
# 7. COLLEGE INFORMATION DATASET
# -------------------------------------------------

for _, row in college_df.iterrows():
    field = row["field"]
    value = row["value"]

    records.append(make_record(
        f"What is the college {field}? Tell me the {field} of P.E.S. Modern College.",
        f"{field}: {value}",
        row["source_url"]
    ))

# Add a combined college contact/location answer.
info_lines = [
    f"• {row['field']}: {row['value']}"
    for _, row in college_df.iterrows()
]
records.append(make_record(
    "Give me college information, address, contact details, email, phone, affiliation and approvals.",
    "College information:\n" + "\n".join(info_lines),
    "college_info.csv"
))


# -------------------------------------------------
# 8. FACILITIES DATASET
# -------------------------------------------------

facility_answer = "Facilities listed in the college dataset:\n" + "\n".join(
    f"• {row['facility']}: {row['official_description']}"
    for _, row in facilities_df.iterrows()
)

records.append(make_record(
    "What facilities are available in the college? Tell me about college infrastructure and facilities.",
    facility_answer,
    "facilities.csv"
))

for _, row in facilities_df.iterrows():
    records.append(make_record(
        f"Does the college have {row['facility']}? Tell me about {row['facility']}.",
        f"{row['facility']}: {row['official_description']}",
        row["source_url"]
    ))


# -------------------------------------------------
# 9. 2026-27 CATEGORY-WISE FEE DATASET
# -------------------------------------------------

def format_rupees(value):
    try:
        return "₹" + format(int(float(value)), ",")
    except (ValueError, TypeError):
        return str(value)


for _, row in current_fees_df.iterrows():
    program = row["program"]
    category = row["category"]
    tuition = format_rupees(row["tuition_fee_inr"])
    development = format_rupees(row["development_fee_inr"])
    total = format_rupees(row["total_fee_inr"])
    year = row["academic_year"]
    notes = row["notes"]

    answer = (
        f"Fee details for {program}, category {category}, academic year {year}:\n"
        f"• Tuition fee: {tuition}\n"
        f"• Development fee: {development}\n"
        f"• Total fee: {total}\n"
        f"Note: {notes}"
    )

    question = (
        f"What is the {year} fee for {program} under {category} category? "
        f"What are the tuition, development and total fees for {program} {category}?"
    )

    records.append(make_record(question, answer, row["source_url"]))


# -------------------------------------------------
# 10. PREPARE THE SEARCHABLE DATA
# -------------------------------------------------

knowledge_df = pd.DataFrame(records)
knowledge_df["clean_question"] = knowledge_df["question"].apply(preprocess_text)

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    sublinear_tf=True
)

question_vectors = vectorizer.fit_transform(
    knowledge_df["clean_question"]
)


# -------------------------------------------------
# 11. CHATBOT RESPONSE FUNCTION
# -------------------------------------------------

def get_response(user_question):

    cleaned_question = preprocess_text(user_question)

    if not cleaned_question:
        return {
            "answer": "Please type a question about the college.",
            "source": "No source",
            "score": 0.0
        }

    user_vector = vectorizer.transform([cleaned_question])

    similarity_scores = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match_index = similarity_scores.argmax()
    best_score = float(similarity_scores[0][best_match_index])

    # If no reliable match is found, do not guess.
    if best_score < 0.16:
        return {
            "answer": (
                "Sorry, I couldn't find verified information about this question "
                "in the available college datasets. Please contact the college "
                "administration for confirmation."
            ),
            "source": "No matching source found",
            "score": round(best_score, 2)
        }

    best_row = knowledge_df.iloc[best_match_index]

    return {
        "answer": best_row["answer"],
        "source": best_row["source"],
        "score": round(best_score, 2)
    }


print(f"NLP Chatbot loaded successfully! {len(knowledge_df)} searchable records ready.")
