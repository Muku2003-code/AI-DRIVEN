# Deployment Guide

This guide explains how to deploy the AI Surveillance Dashboard to production.

## Architecture

- **Frontend**: React + Vite (can deploy to Vercel or Netlify)
- **Backend**: Django REST API (needs Python hosting)

## Frontend Deployment

### Option 1: Deploy to Vercel (Recommended)

1. **Install Vercel CLI** (if not already installed):
   ```bash
   npm i -g vercel
   ```

2. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

3. **Deploy**:
   ```bash
   vercel
   ```
   - Follow the prompts
   - When asked for settings, use defaults
   - Make sure to set the root directory as `frontend`

4. **Set Environment Variables** in Vercel Dashboard:
   - Go to your project settings → Environment Variables
   - Add:
     ```
     VITE_API_URL=https://your-backend-url.com
     VITE_FIREBASE_API_KEY=your_firebase_api_key
     VITE_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
     VITE_FIREBASE_PROJECT_ID=your-project-id
     VITE_FIREBASE_STORAGE_BUCKET=your-project.appspot.com
     VITE_FIREBASE_MESSAGING_SENDER_ID=your-sender-id
     VITE_FIREBASE_APP_ID=your-app-id
     ```

5. **Redeploy** after adding environment variables

### Option 2: Deploy to Netlify

1. **Install Netlify CLI** (if not already installed):
   ```bash
   npm i -g netlify-cli
   ```

2. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

3. **Deploy**:
   ```bash
   netlify deploy --prod
   ```
   - Follow the prompts to login/authorize
   - Use `dist` as the publish directory

4. **Set Environment Variables** in Netlify Dashboard:
   - Go to Site settings → Environment variables
   - Add the same variables as listed for Vercel above

### Manual Deployment (GitHub Integration)

**Vercel:**
1. Push your code to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Click "New Project"
4. Import your GitHub repository
5. Set root directory to `frontend`
6. Add environment variables
7. Deploy

**Netlify:**
1. Push your code to GitHub
2. Go to [netlify.com](https://netlify.com)
3. Click "Add new site" → "Import an existing project"
4. Connect to GitHub and select your repository
5. Set:
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `dist`
6. Add environment variables
7. Deploy

## Backend Deployment

The Django backend needs a Python hosting service. Here are recommended options:

### Option 1: Railway (Recommended - Easy Setup)

1. **Sign up** at [railway.app](https://railway.app)

2. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo" (or upload manually)

3. **Configure**:
   - Root directory: `backend`
   - Build command: `pip install -r requirements.txt`
   - Start command: `python manage.py migrate && python manage.py runserver 0.0.0.0:$PORT`

4. **Set Environment Variables**:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=False
   ALLOWED_HOSTS=your-railway-domain.railway.app,your-custom-domain.com
   CORS_ORIGINS=https://your-frontend-domain.vercel.app,https://your-frontend-domain.netlify.app
   GEMINI_API_KEY=your_gemini_api_key
   ```

5. **Get the backend URL** and update frontend environment variables

### Option 2: Render

1. **Sign up** at [render.com](https://render.com)

2. **Create New Web Service**:
   - Connect your GitHub repository
   - Select "Python 3" environment
   - Root directory: `backend`

3. **Configure**:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn surveillance_dashboard.wsgi:application`

4. **Set Environment Variables** (same as Railway)

5. **Install gunicorn** (add to requirements.txt):
   ```
   gunicorn==21.2.0
   ```

### Option 3: Heroku

1. **Install Heroku CLI**:
   ```bash
   npm install -g heroku
   ```

2. **Login and create app**:
   ```bash
   heroku login
   heroku create your-app-name
   ```

3. **Set up**:
   ```bash
   cd backend
   heroku git:remote -a your-app-name
   ```

4. **Add buildpacks**:
   ```bash
   heroku buildpacks:add heroku/python
   ```

5. **Create Procfile** in `backend/`:
   ```
   web: gunicorn surveillance_dashboard.wsgi:application
   ```

6. **Set environment variables**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   heroku config:set CORS_ORIGINS=https://your-frontend-domain.vercel.app
   heroku config:set GEMINI_API_KEY=your_gemini_api_key
   ```

7. **Deploy**:
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

## Environment Variables Summary

### Frontend (.env or Vercel/Netlify)
```
VITE_API_URL=https://your-backend-url.com
VITE_FIREBASE_API_KEY=...
VITE_FIREBASE_AUTH_DOMAIN=...
VITE_FIREBASE_PROJECT_ID=...
VITE_FIREBASE_STORAGE_BUCKET=...
VITE_FIREBASE_MESSAGING_SENDER_ID=...
VITE_FIREBASE_APP_ID=...
```

### Backend (Railway/Render/Heroku)
```
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-backend-domain.com
CORS_ORIGINS=https://your-frontend-domain.vercel.app,https://your-frontend-domain.netlify.app
GEMINI_API_KEY=your_gemini_api_key
```

## Post-Deployment Checklist

- [ ] Frontend deployed and accessible
- [ ] Backend deployed and accessible
- [ ] Frontend environment variables set (API URL, Firebase)
- [ ] Backend environment variables set (CORS, API keys)
- [ ] CORS configured to allow frontend domain
- [ ] Test emotion detection feature
- [ ] Test heart rate detection feature
- [ ] Test authentication (Firebase)
- [ ] Verify all API endpoints work

## Troubleshooting

### CORS Errors
- Make sure `CORS_ORIGINS` in backend includes your frontend URL
- Check that `ALLOWED_HOSTS` includes your backend domain

### API Connection Issues
- Verify `VITE_API_URL` in frontend points to your backend
- Check backend logs for errors
- Ensure backend is running and accessible

### Build Errors
- Check Node.js version (should be 18+)
- Verify all dependencies are in package.json
- Check build logs for specific errors

## Quick Deploy Commands

### Vercel (Frontend)
```bash
cd frontend
vercel --prod
```

### Netlify (Frontend)
```bash
cd frontend
netlify deploy --prod
```

### Railway (Backend)
- Use Railway dashboard or CLI:
```bash
railway up
```
