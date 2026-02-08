# Vercel Deployment Instructions

## Prerequisites
- GitHub account
- Vercel account (free tier available at vercel.com)
- Code pushed to GitHub repository

## Step-by-Step Deployment

### 1. Push Code to GitHub (if not already done)
```bash
git add .
git commit -m "Phase 2 complete - ready for deployment"
git push origin main
```

### 2. Deploy to Vercel

#### Option A: Using Vercel CLI (Recommended)
```bash
cd frontend
npm install -g vercel
vercel login
vercel
```

Follow the prompts:
- Set up and deploy? **Y**
- Which scope? Select your account
- Link to existing project? **N**
- Project name? **todo-app-frontend** (or your choice)
- Directory? **./frontend**
- Override settings? **N**

#### Option B: Using Vercel Dashboard
1. Go to https://vercel.com
2. Click "New Project"
3. Import your GitHub repository
4. Configure:
   - **Framework Preset**: Next.js
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `.next`

### 3. Set Environment Variables

In Vercel dashboard or during CLI setup:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

**Note**: We'll update this with the actual backend URL after deploying the backend.

### 4. Deploy

Click "Deploy" or run `vercel --prod`

### 5. Get Your Frontend URL

After deployment, you'll get a URL like:
```
https://todo-app-frontend-xyz.vercel.app
```

Save this URL for later!

## Troubleshooting

### Build Fails
- Check that all dependencies are in package.json
- Verify Node.js version compatibility
- Check build logs in Vercel dashboard

### Environment Variables Not Working
- Ensure variable name starts with `NEXT_PUBLIC_`
- Redeploy after adding variables
- Check variable is set in correct environment (Production)

### 404 Errors
- Verify root directory is set to `frontend`
- Check that build output directory is `.next`

## Next Steps

After frontend deployment:
1. Deploy backend to Railway/Render
2. Update NEXT_PUBLIC_API_URL with backend URL
3. Redeploy frontend
4. Test the live application

---

**Ready to deploy?** Run the commands above or let me know if you need help with any step!
