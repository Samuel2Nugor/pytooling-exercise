import typer

app = typer.Typer()

def hello() -> str:
    return"Hello from iot!"

@app.command()
def greet(name: str = typer.Argument("World!", help="Name to greet")):
    print(f"Hello, {name}!")

@app.command()
def version():
    print("Version 0.1.0")

if __name__ == "__main__":
    app()
