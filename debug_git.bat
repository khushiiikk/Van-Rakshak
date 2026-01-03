@echo off
echo --- Git Init --- > git_debug.txt
git init >> git_debug.txt 2>&1
echo --- Git Config --- >> git_debug.txt
git config user.name "Antigravity" >> git_debug.txt 2>&1
git config user.email "antigravity@google.com" >> git_debug.txt 2>&1
echo --- Git Add --- >> git_debug.txt
git add . >> git_debug.txt 2>&1
echo --- Git Status --- >> git_debug.txt
git status >> git_debug.txt 2>&1
echo --- Git Commit --- >> git_debug.txt
git commit -m "Final implementation of Van-Rakshak Project" >> git_debug.txt 2>&1
echo --- Git Log --- >> git_debug.txt
git log -n 1 >> git_debug.txt 2>&1
echo --- Git Remote --- >> git_debug.txt
git remote add origin https://github.com/khushiiikk/Van-Rakshak.git >> git_debug.txt 2>&1
echo --- Git Branch --- >> git_debug.txt
git branch -M main >> git_debug.txt 2>&1
echo --- Git Push --- >> git_debug.txt
git push -v -u origin main --force >> git_debug.txt 2>&1
echo --- Done --- >> git_debug.txt
