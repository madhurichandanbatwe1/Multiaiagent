from setuptools import setup, find_packages

with open("requirements.txt", encoding="utf-8") as f:
    requirements = [
        line.strip()
        for line in f
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="multia_ai_agent",
    version="1.0.1",
    author="Madhuri",
    packages=find_packages(),
    install_requires=requirements,
    python_requires=">=3.10",
)