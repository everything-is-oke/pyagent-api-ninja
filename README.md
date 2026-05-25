# APINinja

APINinja helps you discover, understand, and integrate APIs. Describe what you need and APINinja suggests the best APIs, generates integration code, and handles authentication flows — powered by Xiaomi MiMo V2.5 Pro.

## Features

- **API Discovery**
- **Documentation Parser**
- **Code Generation**
- **Auth Handler**
- **Response Validator**

## Tech Stack

- **Backend**: Python 3 + Flask
- **AI Model**: Xiaomi MiMo V2.5 Pro
- **Frontend**: Tailwind CSS
- **Deployment**: Vercel

## Local Development

```bash
pip install -r requirements.txt
python api/index.py
```

## API

```
POST /api/generate
Content-Type: application/json

{
  "input": "Your message here"
}
```

## Environment Variables

```
MIMO_API_KEY=your_key
MIMO_BASE_URL=https://llm.tbuglabs.com/v1
MIMO_MODEL=mimo/mimo-v2.5
```

## License

MIT
