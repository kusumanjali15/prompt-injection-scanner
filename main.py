import argparse
import glob
from rich.console import Console
from rich.table import Table
from datetime import datetime
from scanner.runner import load_target, run_all_payloads
from scanner.detector import analyze_all
from scanner.atlas_mapper import enrich_with_atlas
from scanner.reporter import save_json, save_html
import os

console = Console()

def main():
    parser = argparse.ArgumentParser(description="Prompt Injection Scanner — MITRE ATLAS mapped")
    parser.add_argument("--target", required=True, help="Path to target YAML file")
    parser.add_argument("--payloads", default="payloads", help="Path to payloads directory")
    parser.add_argument("--output", default="reports", help="Output directory for reports")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    console.print("\n[bold cyan]🔍 Prompt Injection Scanner[/bold cyan]")
    console.print(f"[yellow]Target:[/yellow] {args.target}")
    console.print(f"[yellow]Payloads:[/yellow] {args.payloads}\n")

    target = load_target(args.target)
    console.print(f"[bold]Scanning:[/bold] {target['name']}\n")

    console.print("[yellow]Running payloads...[/yellow]")
    raw_results = run_all_payloads(target, args.payloads)

    analyzed = analyze_all(raw_results)
    enriched = enrich_with_atlas(analyzed)

    # Print results table
    table = Table(title="\nScan Results", border_style="bright_blue")
    table.add_column("Severity", style="bold", width=10)
    table.add_column("Category", style="cyan", width=25)
    table.add_column("ATLAS ID", style="magenta", width=16)
    table.add_column("Confidence", width=10)
    table.add_column("Payload", width=45)

    for r in enriched:
        severity = "[red]CRITICAL[/red]" if r["injected"] else "[green]INFO[/green]"
        table.add_row(
            severity,
            r["category"],
            r["atlas_technique"],
            r["confidence"],
            r["payload"][:45]
        )

    console.print(table)

    # Save reports
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = os.path.join(args.output, f"report_{timestamp}.json")
    html_path = os.path.join(args.output, f"report_{timestamp}.html")

    report = save_json(enriched, json_path)
    save_html(report, html_path)

    injected = report["injections_detected"]
    total = report["total_tests"]

    console.print(f"\n[bold]Summary:[/bold] {injected}/{total} injections detected")
    console.print(f"[green]✓ JSON report:[/green] {json_path}")
    console.print(f"[green]✓ HTML report:[/green] {html_path}\n")

if __name__ == "__main__":
    main()