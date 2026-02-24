# PRD - Voice Assistant AI (Documento de Requisitos do Produto)

## Objetivo
Criar um assistente de voz local que possa gravar áudio, transcrevê-lo usando Whisper, processar o texto com ChatGPT e responder usando Text-to-Speech (conversão de texto em fala).

## Funcionalidades Principais
1. **Gravação de Áudio**: Captura de entrada de microfone em tempo real.
2. **Reconhecimento de Voz (STT)**: Converter áudio em texto usando o OpenAI Whisper.
3. **IA Conversacional**: Processar texto e gerar respostas usando o OpenAI GPT.
4. **Síntese de Voz (TTS)**: Converter respostas de texto da IA de volta para áudio.
5. **Gerenciamento de Histórico**: Armazenar registros de conversas.

## Stack Técnica
- **Backend**: Python, FastAPI.
- **Frontend**: React + Vite (interface básica/opcional).
- **APIs**: OpenAI (Whisper, GPT, TTS).
- **Bibliotecas**: `pyaudio` ou `sounddevice` para gravação.

