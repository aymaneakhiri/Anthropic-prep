import os
from anthropic import Anthropic

# Check if key exists
api_key = os.environ.get("ANTHROPIC_API_KEY")

if not api_key:
    print("❌ ERROR: ANTHROPIC_API_KEY not set in environment")
    print("\nFix: Set it in PowerShell with:")
    print('$env:ANTHROPIC_API_KEY = "sk-ant-..."')
else:
    print(f"✓ API key found: {api_key[:20]}...{api_key[-4:]}")
    print(f"  Length: {len(api_key)} characters")
    
    # Try to create client
    try:
        client = Anthropic(api_key=api_key)
        print("✓ Client created successfully")
    except Exception as e:
        print(f"❌ Client creation failed: {e}")
