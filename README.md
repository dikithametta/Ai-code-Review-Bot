# AI Code Review Bot

This project is a GitHub Action that uses OpenAI/Claude to automatically review Pull Requests.

## Steps to Use
1. Add your OpenAI API key in GitHub Secrets as `OPENAI_API_KEY`.
2. Push this code to your GitHub repo.
3. Create a Pull Request. The bot will auto-review your code.

Tech Stack:
- Python (FastAPI optional)
- GitHub Actions
- GitHub API
- OpenAI GPT-4 or Anthropic Claude
