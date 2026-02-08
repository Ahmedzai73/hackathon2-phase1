# Phase 2 Deployment Guide

## 🚀 Deployment Overview

This guide covers deploying the Todo Full-Stack Application to production.

### Deployment Architecture

```
Frontend (Vercel) → Backend (Railway/Render) → Neon PostgreSQL
```

---

## 📦 Frontend Deployment (Vercel)

### Prerequisites
- GitHub account
- Vercel account (free tier available)
- Code pushed to GitHub repository

### Steps

1. **Push Code to GitHub**
```bash
git add .
git commit -m "Phase 2 complete"
git push origin main
```

2. **Connect to Vercel**
- Go to [vercel.com](https://vercel.com)
- Click "New Project"
- Import your GitHub repository
- Select the `frontend` directory as the root

3. **Configure Build Settings**
- Framework Preset: Next.js
- Root Directory: `frontend`
- Build Command: `npm run build`
- Output Directory: `.next`

4. **Set Environment Variables**
```
NEXT_PUBLIC_API_URL=https://your-backend-url.com
```

5. **Deploy**
- Click "Deploy"
- Wait for build to complete
- Your frontend will be live at `https://your-app.vercel.app`

---

## 🔧 Backend Deployment (Railway)

### Prerequisites
- GitHub account
- Railway account (free tier available)

### Steps

1. **Create New Project on Railway**
- Go to [railway.app](https://railway.app)
- Click "New Project"
- Select "Deploy from GitHub repo"
- Choose your repository

2. **Configure Service**
- Root Directory: `backend`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

3. **Set Environment Variables**
```
DATABASE_URL=your-neon-postgresql-url
SECRET_KEY=your-secret-key-here
BETTER_AUTH_SECRET=your-better-auth-secret
PORT=8000
```

4. **Deploy**
- Railway will automatically deploy
- Get your backend URL from Railway dashboard

5. **Update Frontend Environment**
- Go back to Vercel
- Update `NEXT_PUBLIC_API_URL` with your Railway backend URL
- Redeploy frontend

---

## 🗄️ Database Setup (Neon PostgreSQL)

### Already Configured
Your Neon database is already set up with the connection string:
```
postgresql://neondb_owner:npg_4V0XonAWFSat@ep-fragrant-glade-a4p7zkfb-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
```

### Verify Tables
Tables will be created automatically on first backend startup via SQLModel.

---

## 🔐 Environment Variables Checklist

### Backend (.env)
```bash
DATABASE_URL=postgresql+asyncpg://neondb_owner:npg_4V0XonAWFSat@ep-fragrant-glade-a4p7zkfb-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
SECRET_KEY=your-secret-key-change-this
BETTER_AUTH_SECRET=your-better-auth-secret
```

### Frontend (.env.local)
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000  # Development
# NEXT_PUBLIC_API_URL=https://your-backend.railway.app  # Production
```

---

## 🧪 Pre-Deployment Checklist

- [ ] All code committed to GitHub
- [ ] Environment variables documented
- [ ] Database connection tested
- [ ] API endpoints tested locally
- [ ] Frontend builds successfully
- [ ] Backend starts without errors
- [ ] CORS configured for production domain
- [ ] Secret keys generated and secured

---

## 🔍 Testing Deployment

### Backend Health Check
```bash
curl https://your-backend-url.com/health
# Expected: {"status": "healthy"}
```

### Frontend Check
- Visit your Vercel URL
- Try creating a task
- Verify API calls work
- Check browser console for errors

---

## 🐛 Common Deployment Issues

### Issue: CORS Errors
**Solution**: Add CORS middleware to backend
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Issue: Database Connection Fails
**Solution**:
- Verify DATABASE_URL format includes `postgresql+asyncpg://`
- Check Neon database is active
- Ensure SSL mode is set correctly

### Issue: 502 Bad Gateway
**Solution**:
- Check backend logs in Railway
- Verify PORT environment variable
- Ensure uvicorn binds to 0.0.0.0

### Issue: Environment Variables Not Loading
**Solution**:
- Redeploy after setting variables
- Check variable names match exactly
- Verify no trailing spaces

---

## 📊 Monitoring

### Railway Dashboard
- View logs: Railway dashboard → Your service → Logs
- Monitor metrics: CPU, Memory, Network

### Vercel Dashboard
- View deployments: Vercel dashboard → Your project
- Check build logs for errors
- Monitor function invocations

---

## 🔄 Continuous Deployment

### Automatic Deployments
Both Vercel and Railway support automatic deployments:
- Push to `main` branch → Auto-deploy to production
- Push to `dev` branch → Auto-deploy to preview

### Manual Deployments
- Vercel: Click "Redeploy" in dashboard
- Railway: Click "Deploy" in dashboard

---

## 📝 Post-Deployment Tasks

1. **Update README** with live URLs
2. **Create demo video** (90 seconds max)
3. **Test all features** on production
4. **Submit to hackathon** via form
5. **Share with team** for feedback

---

## 🎯 Deployment Success Criteria

- [ ] Frontend accessible via HTTPS
- [ ] Backend API responding
- [ ] Database connected
- [ ] Can create tasks
- [ ] Can view tasks
- [ ] Can update tasks
- [ ] Can delete tasks
- [ ] Can toggle completion
- [ ] No console errors
- [ ] Mobile responsive

---

## 📞 Support Resources

- **Vercel Docs**: https://vercel.com/docs
- **Railway Docs**: https://docs.railway.app
- **Neon Docs**: https://neon.tech/docs
- **FastAPI Deployment**: https://fastapi.tiangolo.com/deployment/

---

**Ready to Deploy!** 🚀