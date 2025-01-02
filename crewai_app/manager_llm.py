# file: crewai_app/manager_llm.py

import openai
import logging

class MyManagerLLM:
    """
    Gerenciador de LLM para Azure OpenAI.
    Ajuste 'azure_deployment_name' e 'api_base' segundo seu endpoint do Azure.
    Exemplo:
      api_base="https://meu-endpoint.openai.azure.com"
      azure_deployment_name="gpt35turbo"
    """

    def __init__(
        self,
        api_key: str,
        api_base: str,
        azure_deployment_name: str,
        api_version: str = "2023-05-15"
    ):
        """
        :param api_key: Chave da Azure OpenAI (Azure OpenAI Key)
        :param api_base: Ex.: "https://<seu-endpoint>.openai.azure.com"
        :param azure_deployment_name: Nome do deployment no Azure
        :param api_version: Versão do Azure OpenAI (padrão "2023-05-15")
        """
        self.logger = logging.getLogger("MyManagerLLM")

        # Configura OpenAI para modo "azure"
        openai.api_type = "azure"
        openai.api_base = api_base  # Ex.: "https://<resource-name>.openai.azure.com"
        openai.api_version = api_version
        openai.api_key = api_key

        # Guardamos estes atributos se quisermos usar ao chamar
        self.api_key = api_key
        self.api_base = api_base
        self.azure_deployment_name = azure_deployment_name
        self.api_version = api_version

    def generate_prompt(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Exemplo simples de criação de completions via ChatCompletion no Azure.
        Ao invés de model=..., usamos engine=<azure_deployment_name>.
        """
        try:
            response = openai.ChatCompletion.create(
                engine=self.azure_deployment_name,  # Azure OpenAI usa 'engine' 
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature
            )
            content = response.choices[0].message["content"]
            return content
        except Exception as e:
            self.logger.error(f"[MyManagerLLM] Erro ao chamar Azure OpenAI: {e}")
            return f"Erro LLM: {e}"

    def chat(self, system_prompt: str, user_prompt: str, temperature: float = 0.0) -> str:
        """
        Exemplo com system + user, chamando Azure ChatCompletion.
        """
        try:
            response = openai.ChatCompletion.create(
                engine=self.azure_deployment_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature
            )
            return response.choices[0].message["content"]
        except Exception as e:
            self.logger.error(f"[MyManagerLLM.chat] Erro no Azure Chat: {e}")
            return f"Erro Chat LLM: {e}"
