import setuptools

setuptools.setup(
    name="pyspacemouse",
    version="0.1.0",
    author="HIL-SERL",
    author_email="",  
    description="A standalone Python package for the SpaceMouse interface from HIL-SERL code.",
    url="https://github.com/rail-berkeley/hil-serl/tree/main/serl_robot_infra/franka_env/spacemouse",
    project_urls={
        "Original Source": "https://github.com/rail-berkeley/hil-serl/tree/main/serl_robot_infra/franka_env/spacemouse",
    },
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License", # Please verify the license of the original code
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[
        'easyhid',
        'numpy',
    ],
)
