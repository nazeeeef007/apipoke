import argparse
import requests
import time
import json
from rich import print
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.syntax import Syntax

console = Console()

def poke(args=None):
    parser = argparse.ArgumentParser(description='Ping an API endpoint and inspect the response.')
    parser.add_argument('url', help='The API endpoint to call')
    parser.add_argument('-X', '--method', default='GET', help='HTTP method to use')
    parser.add_argument('-d', '--data', help='Form data payload (e.g. "name=value")')
    parser.add_argument('--json', help='Raw JSON payload (e.g. \'{"name":"value"}\')')
    parser.add_argument('-H', '--header', action='append', help='Custom headers, e.g. -H "Authorization: Bearer token"')
    parser.add_argument('--timeout', type=int, default=5, help='Timeout in seconds')
    parser.add_argument('-o', '--output', help='Save response body to a file')
    parser.add_argument('-v', '--verbose', action='store_true', help='Print all response headers')
    args = parser.parse_args(args)

    headers = {}
    if args.header:
        for h in args.header:
            if ':' in h:
                k, v = h.split(':', 1)
                headers[k.strip()] = v.strip()
            else:
                console.print(f"[bold red]❌ Invalid header format:[/bold red] {h}")
                return

    # Set request data
    data = args.data
    json_data = None
    if args.json:
        try:
            json_data = json.loads(args.json)
            headers.setdefault("Content-Type", "application/json")
        except json.JSONDecodeError:
            console.print("[bold red]❌ Invalid JSON payload[/bold red]")
            return

    try:
        start = time.time()
        response = requests.request(
            method=args.method.upper(),
            url=args.url,
            headers=headers,
            data=data,
            json=json_data,
            timeout=args.timeout
        )
        elapsed = int((time.time() - start) * 1000)

        status_color = "green" if response.ok else "red"
        content_type = response.headers.get("Content-Type", "Unknown")

        # Summary panel
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="white")

        table.add_row("Status", f"[{status_color}]{response.status_code} {response.reason}[/{status_color}]")
        table.add_row("Time Taken", f"{elapsed} ms")
        table.add_row("Method", args.method.upper())
        table.add_row("Content-Type", content_type)
        if args.data:
            table.add_row("Form Data", args.data)
        if args.json:
            table.add_row("JSON Payload", args.json)

        console.print(table)

        if args.verbose:
            console.print("\n[bold blue]📨 Response Headers:[/bold blue]")
            for k, v in response.headers.items():
                console.print(f"[bold]{k}[/bold]: {v}")

        console.print("\n[bold green]📄 Response Body:[/bold green]")

        if "application/json" in content_type:
            try:
                parsed = json.loads(response.text)
                syntax = Syntax(json.dumps(parsed, indent=2), "json", theme="monokai", line_numbers=True)
                console.print(syntax)
            except:
                console.print(response.text[:500])
        elif "html" in content_type:
            syntax = Syntax(response.text, "html", theme="monokai", line_numbers=True)
            console.print(syntax)
        else:
            console.print(response.text[:500])

        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(response.text)
            console.print(f"\n💾 [bold green]Response saved to[/bold green] {args.output}")

    except Exception as e:
        console.print(f"[bold red]❌ Error:[/bold red] {e}")
