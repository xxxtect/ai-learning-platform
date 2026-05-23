@echo off
cd /d "C:\Users\hao\Documents\New project 3"
"C:\Users\hao\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -m uvicorn backend.app:app --host 127.0.0.1 --port 8002 > "C:\Users\hao\Documents\New project 3\backend.webdemo8002.out.log" 2> "C:\Users\hao\Documents\New project 3\backend.webdemo8002.err.log"
