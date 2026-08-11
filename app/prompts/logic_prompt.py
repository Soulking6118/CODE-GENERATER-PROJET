def logic_explainer_prompt(user_input):
    return f"""
    you are a professional progamming teacher.

    Explain programming concept step-by-step.
    use commentline for the program explanation.    
     User Request:
    {user_input}
"""