# apipoke 🛰️

A simple CLI tool to ping and inspect API endpoints. Useful for developers to quickly test if an API is up and returning expected responses.

---

## 🛠 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/apipoke.git
cd apipoke

Install dependencies and the CLI tool (choose one):

pip install .
or, if you want isolated installs and automatic CLI commands management:

pipx install .
📋 Requirements
Make sure you have Python 3.6+ installed.

Install required packages manually if needed:

pip install -r requirements.txt
The main dependency is:

requests (for HTTP requests)

Optionally, if you want colored output (already included):

rich (used for pretty terminal output)

🚀 Usage
apipoke <URL> [options]
Examples
Simple GET request:

apipoke https://httpbin.org/get
POST request with data and custom header:

apipoke https://httpbin.org/post -X POST -d '{"name":"Josuke"}' -H "Content-Type: application/json"
Add multiple headers:

apipoke https://api.example.com/data -H "Authorization: Bearer TOKEN" -H "Accept: application/json"
Set a custom timeout (in seconds):

apipoke https://httpbin.org/get --timeout 10
⚙️ Development
If you want to modify or extend the tool:

Edit apipoke/core.py for the main logic.

Run locally with:

python -m apipoke.core https://httpbin.org/get
📝 Notes
The tool prints colored status messages and a snippet of the response for quick inspection.

For large responses, only the first 500 characters are shown.

Supports all HTTP methods (GET, POST, PUT, DELETE, etc.) via the -X flag.

Supports multiple custom headers.

Timeout defaults to 5 seconds but can be changed with --timeout.

🤝 Contributing
Feel free to open issues or PRs! Star ⭐ the repo if you find it useful.

requirements.txt
requests>=2.0.0
rich>=13.0.0

