import os
import asyncio
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress
from rich.prompt import Confirm

from agents.base import AgentRegistry
from agents.specialists import UIAgent, ContentAgent, DesignAgent, ResearchAgent
from core.classifier import TaskClassifier
from core.router import AgentRouter
from core.synthesizer import SynthesisEngine
from dotenv import load_dotenv

load_dotenv()
console = Console()

def main():
    # 1. Initialization
    registry = AgentRegistry()
    registry.register_agent(UIAgent())
    registry.register_agent(ContentAgent())
    registry.register_agent(DesignAgent())
    registry.register_agent(ResearchAgent())

    # Note: Keys are checked in utils/llm.py lazily now
    classifier = TaskClassifier(api_key=None) 
    router = AgentRouter(registry)
    synthesizer = SynthesisEngine()

    console.print(Panel.fit("[bold green]Agentic Router (Planning Mode)[/bold green]", subtitle="Multi-Agent Orchestration"))

    while True:
        user_input = console.input("\n[bold blue]Request > [/bold blue]")
        if user_input.lower() in ["exit", "quit"]:
            break

        # --- Phase 1: Understanding ---
        with Progress() as progress:
            task1 = progress.add_task("[cyan]Understanding Intent...", total=1)
            classification = classifier.classify(user_input)
            progress.update(task1, advance=1)
        
        console.print(f"   [dim]Intent: {classification.task_type} (Confidence: High)[/dim]")

        # --- Phase 2: Planning (The Router) ---
        with Progress() as progress:
            task2 = progress.add_task("[cyan]Formulating Plan...", total=1)
            # Pass original prompt for better context
            plan = router.route(classification, user_input) 
            progress.update(task2, advance=1)

        # --- Phase 3: Plan Visualization (Dry Run) ---
        table = Table(title="Proposed Execution Plan")
        table.add_column("Step", style="cyan", no_wrap=True)
        table.add_column("Agent", style="magenta")
        table.add_column("Task", style="white")
        table.add_column("Reasoning", style="dim")

        for step in plan.steps:
            table.add_row(
                str(step.get("step_id", "?")),
                step.get("agent", "Unknown"),
                step.get("subtask", "")[:60] + "...",
                step.get("reasoning", "")
            )
        
        console.print(table)
        
        # --- Phase 4: Execution Decision ---
        if Confirm.ask("Execute this plan?"):
            with Progress() as progress:
                task3 = progress.add_task("[green]Executing...", total=len(plan.steps))
                results = []
                
                for step in plan.steps:
                    agent_name = step.get("agent")
                    subtask = step.get("subtask")
                    
                    agent = registry.get_agent(agent_name)
                    if agent:
                        # Context injection
                        agent_input = f"{subtask}. \nOriginal Context: {user_input}"
                        record = agent.execute(agent_input)
                        results.append(record)
                        console.print(f"  [green]✓[/green] {agent_name} completed.")
                    else:
                         console.print(f"  [red]✗[/red] Agent {agent_name} not found.")
                    
                    progress.update(task3, advance=1)

                # Synthesis
                task4 = progress.add_task("[magenta]Synthesizing...", total=1)
                final_output = synthesizer.synthesize(results)
                progress.update(task4, advance=1)

            console.print(Panel(final_output, title="Final Output", border_style="green"))
            
            if classification.task_type == "web_page":
                with open("output.html", "w") as f:
                    f.write(final_output)
                console.print("[dim]Saved to output.html[/dim]")
        else:
            console.print("[yellow]Execution skipped by user.[/yellow]")

if __name__ == "__main__":
    main()
