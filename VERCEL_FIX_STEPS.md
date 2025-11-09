# 🔧 Fix Vercel 502 Error - Step by Step

## The Problem
Your Vercel deployment shows `502: BAD_GATEWAY` with `DNS_HOSTNAME_NOT_FOUND` because:
- `VITE_API_URL` environment variable is **NOT SET** in Vercel
- App tries to connect to `http://localhost:8000` (doesn't exist in production)

## ✅ Solution: Set Environment Variables

### Step 1: Go to Vercel Dashboard

1. Visit: **https://vercel.com/dashboard**
2. **Click** on your project name
3. Click **Settings** (in the top menu)
4. Click **Environment Variables** (in the left sidebar)

### Step 2: Add Environment Variables

Click **"Add New"** and add these variables one by one:

#### Required Variable (Most Important):
```
Name: VITE_API_URL
Value: https://your-deployed-backend-url.com
Environment: Production ✅ (and Preview ✅ if you want)
```

**⚠️ Replace `https://your-deployed-backend-url.com` with your actual backend URL!**

#### Firebase Variables (If using Firebase):
```
VITE_FIREBASE_API_KEY = your_firebase_api_key
VITE_FIREBASE_AUTH_DOMAIN = your-project.firebaseapp.com
VITE_FIREBASE_PROJECT_ID = your-project-id
VITE_FIREBASE_STORAGE_BUCKET = your-project.appspot.com
VITE_FIREBASE_MESSAGING_SENDER_ID = your-sender-id
VITE_FIREBASE_APP_ID = your-app-id
```

For each variable:
- Select **Production** environment
- Optionally select **Preview** and **Development**
- Click **Save**

### Step 3: Redeploy

After adding all variables:

1. Go to **Deployments** tab
2. Find your latest deployment
3. Click the **3 dots** (⋯) menu
4. Click **Redeploy**
5. Wait for deployment to complete (~1-2 minutes)

### Step 4: Test

Visit your Vercel URL again. The error should be fixed!

## 🚨 If You Don't Have a Backend URL Yet

You need to deploy your Django backend first. Options:

### Option A: Deploy to Railway (Recommended)
1. Go to [railway.app](https://railway.app)
2. Sign up/login
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Select your repository
6. Set root directory to `backend`
7. Add environment variables (GEMINI_API_KEY, SECRET_KEY, etc.)
8. Deploy
9. Copy the Railway URL (e.g., `https://your-app.railway.app`)
10. Use this URL in `VITE_API_URL`

### Option B: Deploy to Render
1. Go to [render.com](https://render.com)
2. Create new Web Service
3. Connect GitHub repo
4. Set root directory to `backend`
5. Add environment variables
6. Deploy
7. Copy the Render URL
8. Use this URL in `VITE_API_URL`

## 📝 Quick Checklist

- [ ] Deploy backend to Railway/Render/Heroku
- [ ] Get backend deployment URL
- [ ] Go to Vercel Dashboard → Settings → Environment Variables
- [ ] Add `VITE_API_URL` with your backend URL
- [ ] Add Firebase variables (if using Firebase)
- [ ] Redeploy Vercel project
- [ ] Test the deployment
- [ ] Update backend CORS to allow Vercel domain
- [ ] Update Firebase authorized domains

## 🎯 Your Deployment URL

After fixing and redeploying, your app will work at:
```
https://your-project-name.vercel.app
```

The exact URL is shown in your Vercel dashboard.

