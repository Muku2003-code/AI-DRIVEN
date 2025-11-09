# 🚀 Deploy to Vercel - Step by Step

## Quick Deployment Steps

### Step 1: Login to Vercel

Open PowerShell in the `frontend` directory and run:

```powershell
cd frontend
vercel login
```

1. A URL will be shown (e.g., `https://vercel.com/oauth/device?user_code=XXXX-XXXX`)
2. **Visit that URL in your browser**
3. **Enter the code shown** (e.g., `XXXX-XXXX`)
4. **Authorize the CLI** in your browser
5. Wait for "Success! Authentication complete" message

### Step 2: Set Environment Variables

Before deploying, you need to set environment variables. Run these commands:

```powershell
cd frontend
vercel env add VITE_API_URL
# Enter your backend API URL when prompted (e.g., https://your-backend.railway.app)

vercel env add VITE_FIREBASE_API_KEY
# Enter your Firebase API key

vercel env add VITE_FIREBASE_AUTH_DOMAIN
# Enter your Firebase auth domain

vercel env add VITE_FIREBASE_PROJECT_ID
# Enter your Firebase project ID

vercel env add VITE_FIREBASE_STORAGE_BUCKET
# Enter your Firebase storage bucket

vercel env add VITE_FIREBASE_MESSAGING_SENDER_ID
# Enter your Firebase messaging sender ID

vercel env add VITE_FIREBASE_APP_ID
# Enter your Firebase app ID
```

**For each variable:**
- Select **Production** environment
- Optionally select **Preview** and **Development** too

### Step 3: Deploy

Run the deployment:

```powershell
cd frontend
vercel --prod
```

Follow the prompts:
- **Set up and deploy?** → Yes
- **Which scope?** → Select your account
- **Link to existing project?** → No (first time) or Yes (if redeploying)
- **Project name?** → Press Enter for default or enter custom name
- **Directory?** → Press Enter (current directory is fine)

### Step 4: Get Your Deployment URL

After deployment completes, you'll see:
```
✅ Production: https://your-project-name.vercel.app
```

**That's your deployment URL!**

## Alternative: Deploy via Vercel Dashboard

If CLI deployment is complex, use the web dashboard:

1. **Go to**: [vercel.com/new](https://vercel.com/new)
2. **Import your Git repository**
3. **Configure**:
   - Root Directory: `frontend`
   - Framework: Vite
4. **Add Environment Variables** (same as above)
5. **Click Deploy**

## After Deployment

1. **Update Backend CORS**:
   - Add your Vercel URL to `CORS_ALLOWED_ORIGINS` in Django settings
   - Example: `https://your-project.vercel.app`

2. **Update Firebase**:
   - Go to Firebase Console → Authentication → Settings
   - Add authorized domain: `your-project.vercel.app`

3. **Test Your Deployment**:
   - Visit your Vercel URL
   - Test all features

## Quick Deploy Script

I've created a PowerShell script for you. After logging in, run:

```powershell
cd frontend
.\deploy-vercel.ps1
```

This will automatically deploy to production.

