import click
from bot.orders import place_order
from bot.logging_config import logger

@click.command()
@click.option('--symbol', required=True, help='Trading pair e.g. BTCUSDT')
@click.option('--side', required=True, help='BUY or SELL')
@click.option('--type', 'order_type', required=True, help='MARKET or LIMIT')
@click.option('--quantity', required=True, help='Order quantity')
@click.option('--price', default=None, help='Price for LIMIT orders')
def main(symbol, side, order_type, quantity, price):
    """Trading Bot - Binance Futures Testnet"""
    
    click.echo("\n" + "="*50)
    click.echo("ORDER REQUEST SUMMARY")
    click.echo("="*50)
    click.echo(f"Symbol   : {symbol}")
    click.echo(f"Side     : {side}")
    click.echo(f"Type     : {order_type}")
    click.echo(f"Quantity : {quantity}")
    if price:
        click.echo(f"Price    : {price}")
    click.echo("="*50 + "\n")

    try:
        response = place_order(
            symbol, side, order_type, quantity, price
        )

        click.echo("ORDER RESPONSE")
        click.echo("="*50)
        click.echo(f"Order ID     : {response['orderId']}")
        click.echo(f"Status       : {response['status']}")
        click.echo(f"Executed Qty : {response['executedQty']}")
        click.echo(f"Avg Price    : {response['avgPrice']}")
        click.echo("="*50)
        click.echo("\n✅ Order placed successfully!\n")

    except ValueError as e:
        click.echo(f"\n❌ Validation Error: {e}\n")
    except Exception as e:
        click.echo(f"\n❌ Order Failed: {e}\n")

if __name__ == '__main__':
    main()