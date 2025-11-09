# 🚀 Quick Vercel Deployment

## Complete These Steps to Deploy:

### Step 1: Login to Vercel

Open PowerShell in the `frontend` folder and run:

```powershell
cd C:\Users\DELL\Downloads\ui\ui\frontend
vercel login
```

**Then:**
1. Visit the URL shown (e.g., `https://vercel.com/oauth/device?user_code=XXXX-XXXX`)
2. Enter the code shown in the terminal
3. Authorize the CLI in your browser
4. Wait for "Success! Authentication complete"

### Step 2: Deploy

Once logged in, run:

```powershell
vercel --prod
```

**Follow the prompts:**
- Set up and deploy? → **Yes**
- Which scope? → Select your account
- Link to existing project? → **No** (first time)
- Project name? → Press **Enter** for default
- Directory? → Press **Enter** (current directory)

### Step 3: Get Your URL

After deployment, you'll see:
```
✅ Production: https://your-project-name.vercel.app
```

**That's your deployment URL!**

### Step 4: Set Environment Variables (Important!)

After first deployment, set environment variables:

```powershell
vercel env add VITE_API_URL production
# Enter your backend API URL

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
```

Then redeploy:
```powershell
vercel --prod
```

## 🎯 Your Deployment URL Will Be:

After successful deployment, your app will be live at:
```
https://your-project-name.vercel.app
```

The exact URL will be shown in the terminal after deployment completes.
