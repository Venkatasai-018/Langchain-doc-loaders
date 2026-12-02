from langchain_community.document_loaders import WebBaseLoader

web="https://www.flipkart.com/apple-2025-ipad-a16-128-gb-rom-11-inch-wi-fi-only-gaming-a16-bionic-chip-blue/p/itm00526b87c1374?pid=TABHZRUB2TPKMPPW&lid=LSTTABHZRUB2TPKMPPW4CSKJT&hl_lid=&marketplace=FLIPKART&fm=eyJ3dHAiOiJyZWNvIiwicHJwdCI6ImNscCIsIm1pZCI6ImZhY3RCYXNlZFJlY29tbWVuZGF0aW9uL3JlY2VudGx5Vmlld2VkIn0%3D&ctx=eyJkZWxpdmVyZWRCeSI6IiIsImRpc3BsYXlQcmljZSI6IjQ5OTAwIn0%3D&pageUID=1796184248008"
loader=WebBaseLoader(web,verify_ssl=False)

docs=loader.load()


print(docs)