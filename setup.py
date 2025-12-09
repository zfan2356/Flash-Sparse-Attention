from setuptools import setup, find_packages


setup(
    name="flash-sparse-attention",
    version="0.1.0",
    description="Flash Sparse Attention",
    packages=find_packages(exclude=("tests", "tests.*")),
    include_package_data=True,
    install_requires=[],
    python_requires=">=3.8",
)

