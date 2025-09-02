from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
cliente = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
modelo = "gpt-4o-mini"

def categoriza_produto(nome_produto, lista_categorias_possiveis):
  sistema= f"""
      Você é um categorizador de produtos.
      Você deve assumir as categorias presentes na lista abaixo.

      # Lista de Categorias Válidas
      {lista_categorias_possiveis.split(",")}

      # Formato de Saída
      Produto: Nome do Produto
      Categoria: apresente a categoria do produto

      # Exemplo de Saída
      Produto: Controle Dualsense 5
      Categoria: Acessórios gamer

  """

  resposta = cliente.chat.completions.create(
    messages=[
        {
          "role":"system",
          "content": sistema
        },
        {
          "role":"user",
          "content": nome_produto
        },
    ],
    model=modelo
  )

  return resposta.choices[0].message.content

categorias_validas = input("Informe as categorias válidas, separadas por vírgula: \n\n")

while True:
  nome_produto = input("Digite o nome do produto: ")
  texto_resposta = categoriza_produto(nome_produto, categorias_validas)
  print(texto_resposta, end="\n\n")