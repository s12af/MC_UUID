from setuptools import setup, find_packages

setup(
    name="MC_UUID_WMCL",
    version="0.3.0",
    author="s12af",
    description="Minecraft 离线 UUID 生成库",
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    url="https://github.com/s12af/MC_UUID",
    project_urls={
        "Source Code": "https://github.com/s12af/MC_UUID",
        "Bug Tracker": "https://github.com/s12af/MC_UUID/issues",
    },
    keywords=["minecraft", "uuid", "offline", "mc"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Intended Audience :: Developers",
        "Topic :: Games/Entertainment",
    ],
    packages=find_packages(),
    python_requires=">=3.6",
)
