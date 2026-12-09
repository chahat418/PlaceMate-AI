import streamlit as st

def show_tests():

    st.title("📝 Test & Assessment Centre")
    st.write("Evaluate your skills and prepare for placement opportunities.")
    st.divider()

    questions = {

        "Communication Test": [
            ("Choose the correct sentence:",
             ["He go to college.", "He goes to college.",
              "He going to college.", "He gone to college."], 1),

            ("Choose the synonym of Confident:",
             ["Nervous", "Certain", "Weak", "Afraid"], 1),

            ("What is the opposite of Polite?",
             ["Kind", "Rude", "Helpful", "Friendly"], 1),

            ("She _____ working.",
             ["Are", "Am", "Is", "Be"], 2),

            ("Which is best in a professional email?",
             ["Hey!", "Send it now.", "Dear Sir/Madam,", "What's up?"], 2)
        ],

        "Aptitude Test": [
            ("What is 20% of 250?",
             ["25", "40", "50", "60"], 2),

            ("Find the next number: 2, 4, 8, 16, ?",
             ["20", "24", "32", "36"], 2),

            ("5 pens cost ₹50. What is the cost of 1 pen?",
             ["₹5", "₹10", "₹15", "₹20"], 1),

            ("What is the average of 10, 20 and 30?",
             ["15", "20", "25", "30"], 1),

            ("A train travels 60 km in 1 hour. How far in 3 hours?",
             ["120 km", "150 km", "180 km", "200 km"], 2)
        ],

        "Technical Test": [
            ("Which keyword defines a function in Python?",
             ["function", "def", "fun", "define"], 1),

            ("Which data structure follows FIFO?",
             ["Stack", "Queue", "Tree", "Graph"], 1),

            ("Which concept supports data hiding in OOP?",
             ["Inheritance", "Encapsulation", "Polymorphism", "Loop"], 1),

            ("Which symbol ends a statement in C++?",
             [".", ":", ";", ","], 2),

            ("Which of these is a Python list?",
             ["{}", "()", "[]", "<>"], 2)
        ],

        "Coding Challenge": [
            ("Which Python function displays output?",
             ["input()", "print()", "type()", "len()"], 1),

            ("Which operator checks equality in Python?",
             ["=", "==", "!=", ">"], 1),

            ("Which loop is commonly used to iterate over a list?",
             ["for", "switch", "class", "break"], 0),

            ("What is the output of 5 + 3 * 2?",
             ["16", "13", "11", "10"], 2),

            ("Which keyword returns a value from a function?",
             ["print", "return", "break", "continue"], 1)
        ]
    }

    test_type = st.selectbox(
        "Choose Your Test",
        list(questions.keys())
    )

    selected_questions = questions[test_type]

    st.divider()

    st.subheader("🎯 " + test_type)
    st.info("Answer all 5 questions and submit your test.")

    with st.form(key="test_" + test_type):

        answers = []

        for i, (question, options, correct) in enumerate(selected_questions):

            st.markdown(f"### Q{i+1}. {question}")

            answer = st.radio(
                "Select your answer:",
                options,
                key=f"{test_type}_{i}"
            )

            answers.append(answer)

            st.divider()

        submitted = st.form_submit_button(
            "📩 Submit Test",
            use_container_width=True
        )

    if submitted:

        score = 0

        for i, (question, options, correct) in enumerate(selected_questions):

            if answers[i] == options[correct]:
                score += 1

        percentage = (score / len(selected_questions)) * 100

        st.success("Your test has been submitted successfully!")

        st.subheader("📊 Your Test Result")

        col1, col2 = st.columns(2)

        col1.metric("Your Score", f"{score}/5")
        col2.metric("Percentage", f"{percentage:.0f}%")

        st.progress(int(percentage))

        if percentage >= 80:
            st.success("🌟 Excellent Performance!")

        elif percentage >= 50:
            st.info("👍 Good Effort! Keep Practising.")

        else:
            st.warning("💪 More Practice Is Needed!")

        st.divider()

        st.subheader("📋 Answer Review")

        for i, (question, options, correct) in enumerate(selected_questions):

            st.write(f"**Q{i+1}. {question}**")

            if answers[i] == options[correct]:
                st.success("Correct: " + options[correct])

            else:
                st.error("Your Answer: " + answers[i])
                st.info("Correct Answer: " + options[correct])


# Run the test page directly
if __name__ == "__main__":
    st.set_page_config(
        page_title="Test & Assessment Centre",
        page_icon="📝",
        layout="wide"
    )
    show_tests()