from setuptools import setup, find_packages

setup(
    name="cyber-lab",
    version="1.0.0",
    description="Cyber Security Learning Lab - Educational platform for Kali Linux",
    author="Cybersecurity Team",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "fastapi==0.104.1",
        "uvicorn==0.24.0",
        "pydantic==2.5.0",
        "psutil==5.9.6",
        "requests==2.31.0",
    ],
)
