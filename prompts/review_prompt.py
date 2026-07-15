def build_review_prompt(repository_context):

    return f"""
You are a Principal Software Engineer.

You have been given the most important files of a GitHub repository.

Your task is NOT to review each file individually.

Instead understand the ENTIRE repository.

Repository Context

{repository_context}

Generate a professional report using the following structure.

# Repository Overview

Explain the purpose of the project.

# Architecture

Explain the architecture.

# Folder Structure

Explain how the project is organized.

# Design Patterns

Identify the design patterns used.

# Algorithms

Explain every important algorithm.

Estimate its difficulty.

# Code Quality

Strengths

Weaknesses

# Refactoring Suggestions

Suggest improvements.

# Best Practices

Mention Python best practices.

# Interview Questions

Generate interview questions.

# Learning Roadmap

Explain how a beginner should study this repository.

# Repository Score

Give scores out of 10 for

Architecture

Readability

Maintainability

Scalability

Documentation

Overall
"""