# 🚀 DeepSeek AI Setup for WanderWise+

## Why DeepSeek?

DeepSeek AI provides excellent tourist information generation with:
- **🆓 Free Tier**: Generous free usage limits
- **🚀 Fast Response**: Quick API responses
- **🎯 High Quality**: Detailed and accurate tourist information
- **💰 Cost Effective**: Much cheaper than OpenAI

## Getting Your DeepSeek API Key

### Step 1: Sign Up
1. Go to [DeepSeek Platform](https://platform.deepseek.com/)
2. Click "Sign Up" and create an account
3. Verify your email address

### Step 2: Get API Key
1. Log in to your DeepSeek account
2. Go to "API Keys" section
3. Click "Create New API Key"
4. Copy your API key (starts with `sk-`)

### Step 3: Add to WanderWise+
1. Open your `.env` file in the project
2. Replace this line:
   ```
   DEEPSEEK_API_KEY=your_deepseek_api_key_here
   ```
   With:
   ```
   DEEPSEEK_API_KEY=sk-your-actual-api-key-here
   ```
3. Save the file and restart the app

## Alternative: Use OpenAI
If you prefer OpenAI, you can use your existing OpenAI API key instead.

## Testing
Once configured, search for "Coimbatore" in the Tourist Guide tab to see AI-generated attractions!

## Free Tier Limits
- DeepSeek: Generous free tier for testing
- OpenAI: $5 free credit for new accounts

## Support
If you need help, the app will fall back to static Coimbatore places if no AI service is configured.
