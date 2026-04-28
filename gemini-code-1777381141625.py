import asyncio
from deriv_api import DerivAPI

# Replace with your actual API token
APP_ID = '1234' # You can get a free app_id from the Deriv portal
API_TOKEN = 'your_api_token_here'

async def get_balance():
    # Initialize the API connection
    api = DerivAPI(app_id=APP_ID)

    try:
        # Authorize the session
        authorize = await api.authorize(API_TOKEN)
        print(f"Successfully authorized for: {authorize['authorize']['email']}")

        # Get balance
        account_info = await api.balance()
        balance = account_info['balance']['balance']
        currency = account_info['balance']['currency']
        
        print(f"Current Balance: {balance} {currency}")

    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Close the connection
        await api.clear()

if __name__ == "__main__":
    asyncio.run(get_balance())