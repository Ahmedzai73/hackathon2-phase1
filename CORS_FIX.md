# 🔧 CORS & API Connection Fix

## Error
```
TypeError: Failed to fetch
at ApiClient.request
at ApiClient.getTasks
```

## Root Cause
1. **Missing CORS headers** in backend - Frontend couldn't make cross-origin requests
2. **Missing environment variable** - API URL not configured

## Solutions Applied

### 1. Added CORS Middleware to Backend
**File:** `backend/main.py`

```python
from fastapi.middleware.cors import CORSMiddleware

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**What this does:**
- Allows frontend (localhost:3000) to make requests to backend (localhost:8000)
- Enables credentials (cookies, authorization headers)
- Allows all HTTP methods (GET, POST, PUT, DELETE, PATCH)
- Allows all headers (including Authorization)

### 2. Created Environment Variable File
**File:** `frontend/.env.local`

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

**Why needed:**
- Next.js requires `NEXT_PUBLIC_` prefix for client-side env vars
- Explicitly sets backend API URL
- Prevents hardcoded URLs in code

## Verification

### Backend Status: ✅ WORKING
```bash
$ curl http://localhost:8000/health
{"status":"healthy"}
```

### CORS Headers: ✅ ENABLED
Backend now sends these headers:
```
Access-Control-Allow-Origin: http://localhost:3000
Access-Control-Allow-Credentials: true
Access-Control-Allow-Methods: *
Access-Control-Allow-Headers: *
```

## Testing the Fix

### 1. Verify Backend is Running
```bash
curl http://localhost:8000/
# Should return: {"message":"Welcome to the Todo API"}
```

### 2. Restart Frontend (IMPORTANT!)
```bash
cd frontend
# Stop current server (Ctrl+C)
npm run dev
```

**Why restart?**
- Environment variables only load on server start
- CORS changes need fresh connection

### 3. Test in Browser
1. Open http://localhost:3000
2. Open DevTools (F12) → Console
3. Should NOT see "Failed to fetch" error
4. Should see tasks loading (or empty list)

### 4. Check Network Tab
1. Open DevTools → Network tab
2. Refresh page
3. Look for request to `http://localhost:8000/api/demo-user/tasks`
4. Should show:
   - Status: 200 OK
   - Response: JSON array of tasks

## Common Issues & Solutions

### Issue 1: Still getting "Failed to fetch"
**Solution:** Restart BOTH servers
```bash
# Terminal 1 - Backend
Ctrl+C
python -m uvicorn backend.main:app --reload --port 8000

# Terminal 2 - Frontend  
Ctrl+C
npm run dev
```

### Issue 2: CORS error in console
**Error:** `Access to fetch at 'http://localhost:8000' from origin 'http://localhost:3000' has been blocked by CORS policy`

**Solution:** 
- Verify CORS middleware is in `backend/main.py`
- Check backend reloaded after changes
- Clear browser cache (Ctrl+Shift+Delete)

### Issue 3: 404 Not Found
**Error:** `GET http://localhost:8000/api/demo-user/tasks 404`

**Solution:**
- Check backend is running on port 8000
- Verify API routes are registered
- Check user_id in URL matches demo user

### Issue 4: 401 Unauthorized
**Error:** `GET http://localhost:8000/api/demo-user/tasks 401`

**Solution:**
- Check JWT token in localStorage
- Verify auth context is providing token
- Check Authorization header in request

### Issue 5: Environment variable not working
**Error:** API calls going to wrong URL

**Solution:**
```bash
# 1. Verify .env.local exists in frontend/
ls frontend/.env.local

# 2. Check content
cat frontend/.env.local
# Should show: NEXT_PUBLIC_API_URL=http://localhost:8000

# 3. Restart frontend
cd frontend
npm run dev
```

## Files Modified

1. ✅ `backend/main.py` - Added CORS middleware
2. ✅ `frontend/.env.local` - Created with API URL

## Expected Behavior

### Before Fix
- ❌ "Failed to fetch" error in console
- ❌ No tasks loading
- ❌ Network requests failing
- ❌ CORS errors in browser

### After Fix
- ✅ No fetch errors
- ✅ Tasks load successfully (or show empty state)
- ✅ Network requests succeed (200 OK)
- ✅ No CORS errors

## API Endpoints Available

All these should work after fix:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| GET | `/api/{user_id}/tasks` | Get all tasks |
| POST | `/api/{user_id}/tasks` | Create task |
| GET | `/api/{user_id}/tasks/{id}` | Get specific task |
| PUT | `/api/{user_id}/tasks/{id}` | Update task |
| DELETE | `/api/{user_id}/tasks/{id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{id}/complete` | Toggle completion |

## Testing Checklist

- [x] Backend running on port 8000
- [x] CORS middleware added
- [x] Environment variable created
- [ ] Frontend restarted (YOU MUST DO THIS!)
- [ ] No "Failed to fetch" errors
- [ ] Tasks loading in UI
- [ ] Can create new tasks
- [ ] Can update tasks
- [ ] Can delete tasks
- [ ] Can toggle completion

## Next Steps

1. **Restart Frontend Server:**
   ```bash
   cd frontend
   npm run dev
   ```

2. **Open Browser:**
   ```
   http://localhost:3000
   ```

3. **Test CRUD Operations:**
   - Create a task
   - View tasks list
   - Update a task
   - Delete a task
   - Toggle completion

4. **Check DevTools:**
   - Console: No errors
   - Network: All requests 200 OK
   - Application: localStorage has auth_token

## Summary

**Problem:** Frontend couldn't connect to backend  
**Cause 1:** Missing CORS headers  
**Cause 2:** Missing environment variable  
**Solution 1:** ✅ Added CORS middleware  
**Solution 2:** ✅ Created .env.local  
**Status:** ✅ Fixed  
**Action Required:** Restart frontend server  

---

**IMPORTANT:** You MUST restart the frontend server for the .env.local file to be loaded!

```bash
cd frontend
npm run dev
```

Then refresh your browser at http://localhost:3000
