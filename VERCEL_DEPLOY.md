# Deploy to Vercel - Quick Guide

## 🚀 Quick Deployment Steps

### Option 1: Deploy via Vercel Dashboard (Easiest)

1. **Push your code to GitHub**
   ```bash
   git add .
   git commit -m "Ready for Vercel deployment"
   git push origin main
   ```

2. **Go to Vercel**
   - Visit [vercel.com/new](https://vercel.com/new)
   - Sign in with GitHub/GitLab/Bitbucket

3. **Import Your Repository**
   - Click "Import Git Repository"
   - Select your repository
   - Click "Import"

4. **Configure Project**
   - **Framework Preset**: Vite (auto-detected)
   - **Root Directory**: `frontend` (if deploying from monorepo)
   - **Build Command**: `npm run build` (auto-detected)
   - **Output Directory**: `dist` (auto-detected)
   - **Install Command**: `npm install` (auto-detected)

5. **Set Environment Variables**
   Click "Environment Variables" and add:
   
   ```
   VITE_API_URL=https://your-backend-api-url.com
   VITE_FIREBASE_API_KEY=your_firebase_api_key
   VITE_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
   VITE_FIREBASE_PROJECT_ID=your-project-id
   VITE_FIREBASE_STORAGE_BUCKET=your-project.appspot.com
   VITE_FIREBASE_MESSAGING_SENDER_ID=your-sender-id
   VITE_FIREBASE_APP_ID=your-app-id
   ```

6. **Deploy**
   - Click "Deploy"
   - Wait for build to complete (~1-2 minutes)
   - Your app will be live at `https://your-project.vercel.app`

### Option 2: Deploy via Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Login**
   ```bash
   vercel login
   ```

3. **Navigate to frontend**
   ```bash
   cd frontend
   ```

4. **Deploy**
   ```bash
   vercel
   ```
   
   Follow prompts:
   - Link to existing project or create new
   - Set root directory: `frontend` (if deploying from monorepo)
   - Override settings: No (use defaults)

5. **Set Environment Variables**
   ```bash
   vercel env add VITE_API_URL
   vercel env add VITE_FIREBASE_API_KEY
   vercel env add VITE_FIREBASE_AUTH_DOMAIN
   vercel env add VITE_FIREBASE_PROJECT_ID
   vercel env add VITE_FIREBASE_STORAGE_BUCKET
   vercel env add VITE_FIREBASE_MESSAGING_SENDER_ID
   vercel env add VITE_FIREBASE_APP_ID
   ```

6. **Deploy to Production**
   ```bash
   vercel --prod
   ```

## 📋 Required Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `VITE_API_URL` | Your backend API URL | `https://api.example.com` |
| `VITE_FIREBASE_API_KEY` | Firebase API Key | `AIza...` |
| `VITE_FIREBASE_AUTH_DOMAIN` | Firebase Auth Domain | `project.firebaseapp.com` |
| `VITE_FIREBASE_PROJECT_ID` | Firebase Project ID | `your-project-id` |
| `VITE_FIREBASE_STORAGE_BUCKET` | Firebase Storage | `project.appspot.com` |
| `VITE_FIREBASE_MESSAGING_SENDER_ID` | Firebase Sender ID | `123456789` |
| `VITE_FIREBASE_APP_ID` | Firebase App ID | `1:123:web:abc` |

## ✅ Post-Deployment Checklist

1. **Update Backend CORS**
   - Add your Vercel domain to `CORS_ALLOWED_ORIGINS` in Django settings
   - Example: `https://your-project.vercel.app`

2. **Update Firebase Authorized Domains**
   - Go to Firebase Console → Authentication → Settings
   - Add: `your-project.vercel.app`

3. **Test Your Deployment**
   - Visit your Vercel URL
   - Test login/signup
   - Test emotion detection
   - Test heart rate detection

## 🔧 Troubleshooting

### Build Fails
- Check build logs in Vercel dashboard
- Ensure all dependencies are in `package.json`
- Verify TypeScript compilation passes

### API Calls Fail
- Check `VITE_API_URL` is correct
- Verify backend CORS settings
- Check browser console for errors

### Authentication Not Working
- Verify Firebase environment variables
- Check Firebase authorized domains
- Ensure Firebase project is configured

## 📝 Notes

- Vercel automatically deploys on every push to main branch
- Preview deployments are created for pull requests
- Custom domains can be added in project settings
- SSL certificates are automatically provisioned

## 🎉 Success!

Once deployed, your app will be available at:
- **Production**: `https://your-project.vercel.app`
- **Preview**: `https://your-project-git-branch.vercel.app`

