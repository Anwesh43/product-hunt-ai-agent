# Product Hunt AI Agent

An AI agent that searches [Product Hunt](https://www.producthunt.com/), analyses and recommends products, and can generate HTML mockups inspired by those products. It is built with [Pydantic AI](https://ai.pydantic.dev/), uses an OpenAI model, and gets Product Hunt data from [SerpApi](https://serpapi.com/).

The agent writes its results to HTML files, such as product recommendation pages with images or multi-slide mockups of similar apps, and streams its text response to the terminal.

## Features

- **Product search**: finds Product Hunt products that match a query.
- **Product details**: fetches the full overview of a product (description, images, and other metadata).
- **HTML output**: always writes its results as a light-themed HTML page that includes product images.
- **Mockup generation**: when asked for similar products, builds a 3–4 page HTML mockup in slide format with arrow navigation.
- **Streaming responses**: prints the model's output to the terminal as it is generated.

## Example Output

These screenshots are from `ai_productivity_app_mockup.html`, which the agent generated for a prompt asking for AI productivity products and a similar app mockup. They were captured with Playwright at 1440×900 while scrolling from the top of the page to the bottom.

### 1. Hero: the recommended product direction

![Hero section](docs/screenshots/01-hero.png)

### 2. Recommended Product Hunt references

Product cards built from `searchProducts` and `getProductDetails` results, with logos, ratings, review counts, and why each product matters.

![Product Hunt references](docs/screenshots/02-product-references.png)

### 3. Product concept

The new app concept ("FocusFlow AI"), broken down into its core capabilities.

![Product concept](docs/screenshots/03-product-concept.png)

### 4. Clickable slide mockup (4 pages)

A light-themed prototype that you navigate with the ‹ › arrows.

| Slide 1: Today Command Center | Slide 2: Smart Inbox |
|---|---|
| ![Mockup slide 1](docs/screenshots/04-mockup-slide-1.png) | ![Mockup slide 2](docs/screenshots/04-mockup-slide-2.png) |
| **Slide 3: Calendar Brief** | **Slide 4: AI Agents & Task Board** |
| ![Mockup slide 3](docs/screenshots/04-mockup-slide-3.png) | ![Mockup slide 4](docs/screenshots/04-mockup-slide-4.png) |

### 5. Build recommendation

![Build recommendation](docs/screenshots/05-closing.png)

## Project Structure

```
product-hunt-ai-agent/
├── pyproject.toml                    # Poetry project config
├── poetry.lock
├── tests/
└── product_hunt_ai_agent/
    ├── app.py                        # CLI entry point
    ├── test_product_hunt_tool.py     # Manual script to exercise the tools
    ├── agents/
    │   └── ph_ai_agent.py            # Pydantic AI agent definition + streaming runner
    ├── prompts/
    │   └── ph_system_prompt.py       # System prompt for the agent
    ├── services/
    │   ├── base_http_client.py       # Thin wrapper around `requests` GET calls
    │   └── product_hunt_service.py   # SerpApi Product Hunt search/overview calls
    └── tools/
        └── product_hunt_tools.py     # Tools exposed to the agent
```

## How It Works

1. `app.py` joins the command-line arguments into a prompt and passes it to `analyseProductHuntProducts`.
2. `agents/ph_ai_agent.py` creates a Pydantic AI `Agent` with the model `openai:gpt-5.5`, the system prompt, and the tools. It streams the response to stdout.
3. The agent calls these tools from `tools/product_hunt_tools.py`:

   | Tool | Description |
   |------|-------------|
   | `searchProducts(query)` | Searches Product Hunt via SerpApi (`engine=product_hunt`) and returns a list of `{product_id, title}`. |
   | `getProductDetails(productId)` | Fetches a product's overview (`engine=product_hunt_overview`) and returns `product_results`. |
   | `writeHTML(htmlStr, fileName)` | Writes the generated HTML to a file in the current working directory. |

4. `services/product_hunt_service.py` makes the HTTP requests through `BaseHTTPClient`. If a request fails, it returns `{"status": "Error", "message": ...}` instead of raising, so the agent can handle the failure.

## Prerequisites

- Python **3.14+**
- [Poetry](https://python-poetry.org/)
- An **OpenAI API key**
- A **SerpApi API key**

## Setup

1. Install the dependencies:

   ```bash
   poetry install
   ```

2. Create a `.env` file in the project root (it is git-ignored):

   ```env
   OPENAI_API_KEY=your-openai-api-key
   SERP_API_KEY=your-serpapi-api-key
   SERP_BASE_URL=https://serpapi.com
   ```

   | Variable | Purpose |
   |----------|---------|
   | `OPENAI_API_KEY` | Used by Pydantic AI to call the OpenAI model. |
   | `SERP_API_KEY` | SerpApi key for the Product Hunt engines. |
   | `SERP_BASE_URL` | Base URL for SerpApi. Requests go to `{SERP_BASE_URL}/search`. |

## Usage

Modules use imports relative to the `product_hunt_ai_agent/` package directory (e.g. `from tools.product_hunt_tools import ...`), so **run the scripts from inside that directory**:

```bash
cd product_hunt_ai_agent
poetry run python app.py "Recommend the top AI productivity tools"
```

Other example prompts:

```bash
poetry run python app.py "Find note-taking apps and show them with images"
poetry run python app.py "Create a mockup of an app similar to the best AI agent products"
```

The agent streams its reasoning and summary to the terminal and writes HTML files (for example `ai_productivity_app_mockup.html`) to the current working directory. Open them in a browser to see the results.

> `app.py` only runs when at least one argument is provided.

### Testing the tools manually

`test_product_hunt_tool.py` calls the tools directly without the LLM. It searches for `"productivity"`, saves the results to `test_ph_search.json`, then saves the first product's details to `test_ph_details.json`:

```bash
cd product_hunt_ai_agent
poetry run python test_product_hunt_tool.py
```

## Customisation

- **Model**: change the `model` argument in `agents/ph_ai_agent.py` (any model string that Pydantic AI supports).
- **Behaviour / output style**: edit `SYSTEM_PROMPT` in `prompts/ph_system_prompt.py` (theme, number of mockup slides, etc.).
- **New tools**: add a function in `tools/product_hunt_tools.py` and append it in `getTools()`.

## Notes

- `.env`, `*.json`, and `*.html` files are git-ignored, so generated output and secrets are not committed.
- The `tests/` package is currently empty.
