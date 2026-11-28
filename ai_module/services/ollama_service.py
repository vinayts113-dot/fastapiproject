from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from ai_module.services.database_schema import DB_SCHEMA,TBL_RELATIONSHIPS


llm=ChatOllama(
    model="qwen2.5-coder:3b",temperature=0,
    num_ctx=4096,
    num_predict=512
)


prompt = ChatPromptTemplate.from_messages([
    ("system", """
        You are an expert database developer.

        Generate SQL queries based on the provided schema.

        Rules:
        1. Use only the provided tables and columns.
        2. Follow the defined relationships.
        3. Do not invent columns or tables.
        4. Generate SQL for the specified database.
        5. Return only SQL.
        6. Use allias short name for tables while join using
    """),

    ("human", """
        Database: {database}

        Schema:
        {schema}

        Question:
        {question}
    """)
])

sql_chain=prompt | llm | StrOutputParser()

def generate_sql(question,database):
    result =sql_chain.invoke({
        "database":database,
        "schema":DB_SCHEMA + TBL_RELATIONSHIPS,
        "question":question
    })

    return result