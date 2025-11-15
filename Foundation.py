## LLM -> large language model are a ai model train to understand the human language
## like chatgpt,gemini,deepseek
       
            # how LLM works

        # user --------> LLM ------------> answer

            # generative      pre-trained       transformer
                # nature      pre-trained data     reality


# a gpt is a ml model that predicet the next token based on the input token and return the output it does it again and again



                #tokens 
            # A =1  , B =2 , C= 3 , D =4
# the char that we human use are map number and are used by gpt models

# Hi I got a job

# <|im_start|>system<|im_sep|>You are a helpful assistant<|im_end|><|im_start|>user<|im_sep|>Hi I got a job<|im_end|><|im_start|>assistant<|im_sep|>

# 200264, 17360, 200266, 3575, 553, 261, 10297, 29186, 200265, 200264, 1428, 200266, 12194, 357, 3508, 261, 3349, 200265, 200264, 173781, 200266



# converting the user input into some number so that gpt can understand it and then gpt detokinzed the gpt output to show it the user

import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")



text = "Hey There my name is Nikhil"

tokens = enc.encode(text)
# Tokens [25216, 3274, 922, 1308, 382, 478, 18226, 311]
print("Tokens",tokens)

decoded  = enc.decode([25216, 3274, 922, 1308, 382, 478, 18226, 311])
print("decoded",decoded)

            #vector embeddings

# Vector embeddings are numerical representations of data—such as text, images, audio, or other unstructured information—transformed into vectors, which are arrays of numbers that capture the semantic meaning, context, and relationships within the data.
#  These embeddings allow machine learning models to process and understand complex, non-numerical data by converting it into a format suitable for mathematical operations.


            #position emcodding



            # self attention
            # vector embedding that can talk to each other to get the meaning of the word even if they are on the same position
            