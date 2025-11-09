# 🔧 Fix Vercel 502 Bad Gateway Error

## Problem
The error `DNS_HOSTNAME_NOT_FOUND` occurs because:
- `VITE_API_URL` environment variable is not set in Vercel
- The app is trying to connect to `http://localhost:8000` (which doesn't exist in production)

## Solution: Set Environment Variables in Vercel

### Option 1: Via Vercel Dashboard (Easiest)

1. **Go to your Vercel project dashboard**
   - Visit [vercel.com/dashboard](https://vercel.com/dashboard)
   - Click on your project

2. **Go to Settings → Environment Variables**

3. **Add these environment variables:**

   ```
   VITE_API_URL=https://your-backend-url.com
   VITE_FIREBASE_API_KEY=your_firebase_api_key
   VITE_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
   VITE_FIREBASE_PROJECT_ID=your-project-id
   VITE_FIREBASE_STORAGE_BUCKET=your-project.appspot.com
   VITE_FIREBASE_MESSAGING_SENDER_ID=your-sender-id
   VITE_FIREBASE_APP_ID=your-app-id
   ```

   **Important:** Replace `https://your-backend-url.com` with your actual deployed backend URL!

4. **For each variable:**
   - Select **Production** environment
   - Optionally select **Preview** and **Development** too
   - Click **Save**

5. **Redeploy:**
   - Go to **Deployments** tab
   - Click the **3 dots** (⋯) on the latest deployment
   - Click **Redeploy**
   - Or push a new commit to trigger automatic redeploy

### Option 2: Via Vercel CLI

```powershell
cd C:\Users\DELL\Downloads\ui\ui\frontend

# Set environment variables
vercel env add VITE_API_URL production
# Enter your backend URL when prompted (e.g., https://your-backend.railway.app)

vercel env add VITE_FIREBASE_API_KEY production
# Enter your Firebase API key

vercel env add VITE_FIREBASE_AUTH_DOMAIN production
# Enter your Firebase auth domain

vercel env add VITE_FIREBASE_PROJECT_ID production
# Enter your Firebase project ID

vercel env add VITE_FIREBASE_STORAGE_BUCKET production
# Enter your Firebase storage bucket

vercel env add VITE_FIREBASE_MESSAGING_SENDER_ID production
# Enter your Firebase messaging sender ID

vercel env add VITE_FIREBASE_APP_ID production
# Enter your Firebase app ID

# Redeploy
vercel --prod
```

## ⚠️ Important: You Need a Deployed Backend!

Before setting `VITE_API_URL`, you need to deploy your Django backend. Options:

### Option A: Deploy Backend to Railway
1. Go to [railway.app](https://railway.app)
2. Create new project
3. Connect your GitHub repo
4. Select the `backend` folder
5. Set environment variables
6. Deploy
7. Get your Railway URL (e.g., `https://your-app.railway.app`)

### Option B: Deploy Backend to Render
1. Go to [render.com](https://render.com)
2. Create new Web Service
3. Connect your GitHub repo
4. Select the `backend` folder
5. Set environment variables
6. Deploy
7. Get your Render URL (e.g., `https://your-app.onrender.com`)

### Option C: Use a Temporary Backend URL
If you don't have a deployed backend yet, you can:
1. Use a mock API service temporarily
2. Or deploy the backend first, then update VITE_API_URL

## Quick Fix Steps

1. **Deploy your backend** (Railway, Render, or Heroku)
2. **Get your backend URL** (e.g., `https://your-backend.railway.app`)
3. **Set `VITE_API_URL` in Vercel** to your backend URL
4. **Set all Firebase environment variables** in Vercel
5. **Redeploy** your Vercel project
6. **Test** your deployment

## After Fixing

Once environment variables are set and you redeploy:
- The app will connect to your deployed backend
- The 502 error should be resolved
- Your app should work correctly

## Verify Environment Variables

To check if variables are set:
```powershell
cd frontend
vercel env ls
```

This will show all environment variables for your project.

