from sentence_transformers import SentenceTransformer
import chromadb
from transformers import pipeline
import uuid

pipe = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
)

transformer = SentenceTransformer("all-MiniLM-L6-v2")

client= chromadb.Client()
collection = client.create_collection("my_collection")

base_memory = "Wais loves python language and AI development."
base_memory_vector= transformer.encode(base_memory).tolist()

collection.add(
    documents=[base_memory],
    embeddings=[base_memory_vector],
    ids=[str(uuid.uuid4())]
)

print("AI Ready \n")


while True:
    user=input("you :")
    if user== "exit":
        break

    user_vector= transformer.encode(user).tolist()

    find_result = collection.query(
        query_embeddings=[user_vector],
        n_results=2
    )
    memories = find_result["documents"][0]
    memory_text = "\n".join(memories)
    

    prompt=f"""
<|system|>
you are a helpfull assistant for teaching and talking
Past memories:
{memory_text}
<|user|>
{user}
<|assistant|>
"""
   
    result = pipe(
    prompt,
    max_new_tokens=60,
    do_sample=True,
    temperature=0.7,
    return_full_text=False

)    
    answer = result[0]["generated_text"]
    # generated = result[0]["generated_text"]
    # answer = generated[len(prompt):]

    print("\nAi",answer)
    vector_answer = transformer.encode(answer).tolist()
    collection.add(
    documents = [
       f"User:{user}\nAssistant:{answer}"
    ],
    embeddings = [user_vector],
    ids= [
        str(uuid.uuid4())
    ]
)
   

