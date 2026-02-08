# Railway Backend Deployment Instructions

## Prerequisites
- GitHub account
- Railway account (free tier available at railway.app)
- Code pushed to GitHub repository

## Step-by-Step Deployment

### 1. Create Railway Account
1. Go to https://railway.app
2. Sign up with GitHub
3. Verify your account

### 2. Create New Project

#### Option A: Using Railway CLI
```bash
npm install -g @railway/cli
railway login
cd backend
railway init
railway up
```

#### Option B: Using Railway Dashboard (Recommended)
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Choose your repository
4. Railway will auto-detect it's a Python project

### 3. Configure Service

In Railway dashboard:

**Settings → General:**
- **Root Directory**: `backend`
- **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

**Settings → Variables:**
Add these environment variables:

```bash
DATABASE_URL=postgresql+asyncpg://neondb_owner:npg_4V0XonAWFSat@ep-fragrant-glade-a4p7zkfb-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require

SECRET_KEY=your-secret-key-change-this-to-something-secure

PORT=8000
```

**Generate a secure SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 4. Deploy

Railway will automatically deploy after configuration.

### 5. Get Your Backend URL

After deployment, you'll get a URL like:
```
https://todo-backend-production-xyz.up.railway.app
```

**Important**: Copy this URL!

### 6. Update Frontend Environment Variable

Go back to Vercel:
1. Open your project
2. Go to Settings → Environment Variables
3. Update `NEXT_PUBLIC_API_URL`:
   ```
   NEXT_PUBLIC_API_URL=https://todo-backend-production-xyz.up.railway.app
   ```
4. Redeploy frontend

### 7. Configure CORS (if needed)

If you get CORS errors, add this to `backend/main.py`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend-url.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Alternative: Deploy to Render

### Render Deployment Steps

1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect your repository
5. Configure:
   - **Name**: todo-backend
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Add environment variables (same as Railway)
7. Click "Create Web Service"

## Verify Deployment

### Test Backend Health
```bash
curl https://your-backend-url.com/health
```

Expected response:
```json
{"status": "healthy"}
```

### Test API Docs
Visit: `https://your-backend-url.com/docs`

You should see the FastAPI Swagger documentation.

## Troubleshooting

### Build Fails
- Check requirements.txt is complete
- Verify Python version (3.13+)
- Check Railway/Render logs

### Database Connection Fails
- Verify DATABASE_URL format
- Check Neon database is active
- Ensure SSL mode is correct

### 502 Bad Gateway
- Check start command is correct
- Verify PORT environment variable
- Check application logs

### CORS Errors
- Add CORS middleware (see step 7)
- Verify frontend URL is whitelisted
- Check credentials setting

## Monitoring

### Railway Dashboard
- View logs: Project → Service → Logs
- Monitor metrics: CPU, Memory, Network
- Check deployments: Deployments tab

### Render Dashboard
- View logs: Service → Logs
- Monitor metrics: Metrics tab
- Check events: Events tab

## Next Steps

After backend deployment:
1. ✅ Update frontend with backend URL
2. ✅ Test all features on live site
3. ✅ Create demo video
4. ✅ Submit to hackathon

---

**Ready to deploy?** Choose Railway or Render and follow the steps above!
