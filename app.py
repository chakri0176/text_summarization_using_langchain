import validators, streamlit as st
from langchain.prompts import PromptTemplate
from langchain.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import YoutubeLoader, UnstructuredURLLoader
from langchain_groq import ChatGroq

st.set_page_config(page_title="Langchain: Summarize Text from YT or Any Websites", page_icon="🪶")
st.title("🪶 Langchain: Summarize Text from YT or Any Websites")
st.subheader("Summarize URL..")


st.sidebar.title("Settings")
with st.sidebar:
    groq_api_key = st.text_input(label="Enter the Groq API key..",value="",type="password")

url = st.text_input("url",label_visibility="collapsed")
if groq_api_key:
    
    prompt_template = """
    Provide the summary in following content in 300 words only.
    content:{text}
    """
    prompt = PromptTemplate(template=prompt_template,input_variables=["text"],)


    llm = ChatGroq(groq_api_key=groq_api_key,model="gemma2-9b-it")

    if st.button("Summarize the content from the URL.."):
        if not groq_api_key.strip() or not url.strip():
            st.error("Please enter the information...")
        elif not validators.url(url):
            st.error("Please enter the valid URL...")
        else:
            try:
                with st.spinner("Loading..."):
                    if ("youtube.com" in url) or ("youtu.be" in url):
                        loader = YoutubeLoader.from_youtube_url(youtube_url=url,add_video_info=True,language=["en", "en-US"], translation="en")    
                    else:
                        loader = UnstructuredURLLoader(urls=[url],ssl_verify=True,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                "AppleWebKit/537.36 (KHTML, like Gecko) "
                                "Chrome/116.0.0.0 Safari/537.36"},)
                        
                    docs = loader.load()
                    
                    
                    #Creaing chain for summarization
                    
                    chain = load_summarize_chain(llm,chain_type="stuff",prompt=prompt)
                    result = chain.invoke({"input_documents":docs})
                    summary_result = result.get("output_text", result) if isinstance(result, dict) else result
                    st.success(summary_result)
            
            except Exception as e:
                st.exception(f"Exception:{e}")
                
    