from survey import AnonymousSurvey

# Define a question, and make a survey
question = "What language did you first learn to speak?"
language_survey = AnonymousSurvey(question)

#show the question and store responses to question
language_survey.show_question()
print("Enter 'q' at any time to exit")
while True:
    response = input("Language: ")
    if response == 'q':
        break
    language_survey.store_responses(response)

#show results of survey
print("thank you to everyone who participated in the survey")
language_survey.show_results()

