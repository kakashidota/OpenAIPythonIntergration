from openai import OpenAI
client = OpenAI()

#Del 1
#response = client.responses.create(model="gpt-5", input="What time is it in new york currently, i am in sweden, the time is 17:38")

#print(response.output_text)

#------------------------------------------------------------

#Del 2
'''
response = client.responses.create(model="gpt-5", input=[{
    "role":"user",
    "content" : [{
        "type" : "input_text",
        "text": "Whats the name of the character",
    },
    {
        "type" : "input_image",
        "image_url" : "https://preview.redd.it/whats-your-popular-opinion-on-ed-edd-eddy-v0-ymjfzouy8rkc1.jpeg?auto=webp&s=1d18c392718a657401f501d10af668ef4ec4cbbd"
    }]
}])

print(response.output_text)


#-------------------------------------------------------------------


#Del 3
response = client.responses.create(model="gpt-5", tools=[{"type":"web_search"}], input="What was one posetive news story from today")

print(response.output_text)


#Del 4
stream = client.responses.create(model="gpt-5", input=[{
    "role" : "user",
    "content" : "Say 'double bubble bath' ten times fast"
}], stream=True)

for event in stream:
    print(event)

#Del 5
response = client.responses.create(model="gpt-5", 
                                   reasoning={"effort" : "high"}, 
                                   instructions="Talk like a professor", 
                                   input="Are semicolons needed in python?")


print(response.output_text)
'''
