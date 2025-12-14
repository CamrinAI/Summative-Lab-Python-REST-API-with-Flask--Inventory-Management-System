import click
import requests

API_URL = "http://127.0.0.1:5000"

@click.group()
def cli():
    """CLI for Inventory Management System"""

@cli.command()
@click.option("--name", required=True)
@click.option("--price", type=float, required=True)
@click.option("--stock", type=int, required=True)
def add(name, price, stock):
    resp = requests.post(f"{API_URL}/inventory", json={"name": name, "price": price, "stock": stock})
    click.echo(resp.json())

@cli.command()
@click.option("--id", "item_id", type=int, required=True)
def get(item_id):
    resp = requests.get(f"{API_URL}/inventory/{item_id}")
    click.echo(resp.json())

@cli.command()
def list():
    resp = requests.get(f"{API_URL}/inventory")
    click.echo(resp.json())

@cli.command()
@click.option("--id", "item_id", type=int, required=True)
@click.option("--name", default=None)
@click.option("--price", type=float, default=None)
@click.option("--stock", type=int, default=None)
def update(item_id, name, price, stock):
    payload = {k: v for k, v in {"name": name, "price": price, "stock": stock}.items() if v is not None}
    resp = requests.patch(f"{API_URL}/inventory/{item_id}", json=payload)
    click.echo(resp.json())

@cli.command()
@click.option("--id", "item_id", type=int, required=True)
def delete(item_id):
    resp = requests.delete(f"{API_URL}/inventory/{item_id}")
    click.echo(resp.json())

@cli.command()
@click.option("--barcode", default=None)
@click.option("--name", default=None)
def search(barcode, name):
    params = {k: v for k, v in {"barcode": barcode, "name": name}.items() if v}
    resp = requests.get(f"{API_URL}/inventory/search", params=params)
    click.echo(resp.json())

if __name__ == "__main__":
    cli()
