from setuptools import setup, find_packages

setup(
    name='bugexec',
    version='0.1.0',
    description='Python 2.6 QA repo: Data Flow bugs + Beniget-incompatible',
    packages=find_packages(),
    package_data={'bugexec': ['src/*.src']},
    classifiers=[
        'Programming Language :: Python :: 2',
        'Programming Language :: Python :: 2.6',
    ],
)
