@echo off
cd /d "C:\Users\hao\Documents\New project 3\frontend"
set NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8002
npm.cmd run dev -- --port 3001 > "C:\Users\hao\Documents\New project 3\frontend\frontend.webdemo3001.out.log" 2> "C:\Users\hao\Documents\New project 3\frontend\frontend.webdemo3001.err.log"
