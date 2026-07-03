import click
import yaml
from rich.console import Console
from agents.rosie import RosieAgent

console = Console()

@click.group()
def cli():
    """Rosie License Reclamation CLI"""
    pass

@cli.command()
@click.option("--config", default="configs/policy.yaml", help="Policy config file")
def monitor(config):
    """Monitor license usage"""
    console.print("[bold green]Starting Rosie in monitor mode...[/bold green]")
    agent = RosieAgent(config)
    agent.observe()

@cli.command()
@click.option("--config", default="configs/policy.yaml", help="Policy config file")
def reclaim(config):
    """Run license reclamation workflow"""
    console.print("[bold yellow]Running license reclamation...[/bold yellow]")
    agent = RosieAgent(config)
    agent.reclaim()

@cli.command(name="reclaim_user")
@click.option("--user", required=True, help="User ID to reclaim license from")
def reclaim_user(user):
    """Reclaim license for a specific user"""
    console.print(f"[bold red]Reclaiming license for {user}...[/bold red]")
    agent = RosieAgent()
    agent.reclaim_user(user)

if __name__ == "__main__":
    cli()
