from pptx import Presentation

def create_presentation():
    # Create a presentation
    presentation = Presentation()

    # Slide 1: Title Slide
    slide_1 = presentation.slides.add_slide(presentation.slide_layouts[0])
    title = slide_1.shapes.title
    subtitle = slide_1.placeholders[1]
    title.text = "Plant Disease Recognizer"
    subtitle.text = "Identify Plant Diseases and Get Recommendations"

    # Slide 2: Introduction
    slide_2 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_2.shapes.title
    content = slide_2.placeholders[1]
    title.text = "Introduction"
    content.text = (
        "Plant diseases significantly impact agricultural productivity. "
        "Early detection and treatment are crucial to reduce losses. "
        "The 'Plant Disease Recognizer' app leverages AI technology to provide a solution."
    )

    # Slide 3: Literature Review
    slide_3 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_3.shapes.title
    content = slide_3.placeholders[1]
    title.text = "Literature Review"
    content.text = (
        "Existing research highlights the role of AI in plant disease detection. "
        "However, many solutions lack user-friendliness and comprehensive datasets. "
        "This app addresses these gaps by improving usability and accuracy."
    )

    # Slide 4: About the App
    slide_4 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_4.shapes.title
    content = slide_4.placeholders[1]
    title.text = "About the App"
    content.text = (
        "The 'Plant Disease Recognizer' app uses AI to identify plant diseases from images "
        "and offers customized recommendations for treatment."
    )

    # Slide 5: How It Works
    slide_5 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_5.shapes.title
    content = slide_5.placeholders[1]
    title.text = "How It Works"
    content.text = (
        "1. Upload a plant image.\n"
        "2. AI analyzes the image.\n"
        "3. The app identifies the disease and provides actionable recommendations."
    )

    # Slide 6: Features
    slide_6 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_6.shapes.title
    content = slide_6.placeholders[1]
    title.text = "Features"
    content.text = (
        "- Accurate disease recognition using advanced AI.\n"
        "- Customized treatment recommendations.\n"
        "- User-friendly interface with easy navigation."
    )

    # Slide 7: Tools and Technologies
    slide_7 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_7.shapes.title
    content = slide_7.placeholders[1]
    title.text = "Tools and Technologies"
    content.text = (
        "- AI/ML Models (e.g., TensorFlow, PyTorch).\n"
        "- Python programming language.\n"
        "- Dataset preprocessing and integration techniques."
    )

    # Slide 8: Results and Discussions
    slide_8 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_8.shapes.title
    content = slide_8.placeholders[1]
    title.text = "Results and Discussions"
    content.text = (
        "- Model accuracy: 90%+ for disease recognition.\n"
        "- Positive feedback from early users.\n"
        "- Potential to significantly reduce agricultural losses."
    )

    # Slide 9: Future Work
    slide_9 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_9.shapes.title
    content = slide_9.placeholders[1]
    title.text = "Future Work"
    content.text = (
        "- Expand the dataset to include more plant species and diseases.\n"
        "- Add multilingual support for global accessibility.\n"
        "- Develop offline capabilities for areas with limited internet access."
    )

    # Slide 10: Conclusion
    slide_10 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_10.shapes.title
    content = slide_10.placeholders[1]
    title.text = "Conclusion"
    content.text = (
        "The 'Plant Disease Recognizer' app is a powerful tool for farmers and gardeners, "
        "helping them detect diseases early and take timely actions to reduce losses."
    )

    # Slide 11: References
    slide_11 = presentation.slides.add_slide(presentation.slide_layouts[1])
    title = slide_11.shapes.title
    content = slide_11.placeholders[1]
    title.text = "References"
    content.text = (
        "- Research papers on AI in agriculture.\n"
        "- Publicly available plant disease datasets.\n"
        "- Tools and technologies like TensorFlow and Python."
    )

    # Save the presentation
    presentation.save("C:\\Users\\Ali Computers\\Desktop\\Plant_Disease_Recognizer_Presentation.pptx")


# Call the function to create the presentation
create_presentation()
print("Presentation created successfully!")

