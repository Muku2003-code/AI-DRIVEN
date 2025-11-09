# 🚀 Quick Fix: Set Vercel Environment Variables

## The Problem
Your Vercel deployment is showing `502: BAD_GATEWAY` with `DNS_HOSTNAME_NOT_FOUND` because the `VITE_API_URL` environment variable is not set.

## Quick Fix (Choose One Method)

### Method 1: Vercel Dashboard (Recommended)

1. **Go to**: [vercel.com/dashboard](https://vercel.com/dashboard)
2. **Click** on your project
3. **Go to**: Settings → Environment Variables
4. **Add this variable first** (most important):
   ```
   Name: VITE_API_URL
   Value: https://your-deployed-backend-url.com
   Environment: Production (and Preview if you want)
   ```
5. **Add Firebase variables** (if using Firebase):
   ```
   VITE_FIREBASE_API_KEY=your_key
   VITE_FIREBASE_AUTH_DOMAIN=your_domain
   VITE_FIREBASE_PROJECT_ID=your_id
   VITE_FIREBASE_STORAGE_BUCKET=your_bucket
   VITE_FIREBASE_MESSAGING_SENDER_ID=your_sender_id
   VITE_FIREBASE_APP_ID=your_app_id
   ```
6. **Redeploy**: Go to Deployments → Click "Redeploy" on latest deployment

### Method 2: Vercel CLI

```powershell
cd C:\Users\DELL\Downloads\ui\ui\frontend

# Add the most important variable first
vercel env add VITE_API_URL production
# When prompted, enter your deployed backend URL
# Example: https://your-backend.railway.app

# Add Firebase variables (if needed)
vercel env add VITE_FIREBASE_API_KEY production
vercel env add VITE_FIREBASE_AUTH_DOMAIN production
vercel env add VITE_FIREBASE_PROJECT_ID production
vercel env add VITE_FIREBASE_STORAGE_BUCKET production
vercel env add VITE_FIREBASE_MESSAGING_SENDER_ID production
vercel env add VITE_FIREBASE_APP_ID production

# Redeploy
vercel --prod
```

## ⚠️ Important Notes

1. **You need a deployed backend URL** - The `VITE_API_URL` must point to a real, deployed backend (not localhost)
2. **Backend must allow CORS** - Your Django backend must allow requests from your Vercel domain
3. **Redeploy after setting variables** - Environment variables only take effect after redeployment

## If You Don't Have a Backend URL Yet

You have two options:

1. **Deploy your backend first** (recommended):
   - Use Railway, Render, or Heroku
   - Get the deployment URL
   - Use that URL in `VITE_API_URL`

2. **Use mock data temporarily**:
   - The app will fall back to mock data if API calls fail
   - But some features won't work (emotion detection, heart rate, etc.)

## After Setting Variables

1. **Redeploy** your Vercel project
2. **Wait for deployment** to complete (~1-2 minutes)
3. **Visit your Vercel URL** again
4. **The error should be fixed!**

