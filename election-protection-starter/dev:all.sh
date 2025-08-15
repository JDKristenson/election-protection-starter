#!/bin/bash
npm --prefix frontend install &
npm --prefix backend install &
wait
npm --prefix backend run dev > backend.log 2>&1 &
npm --prefix frontend run dev > frontend.log 2>&1 &
echo "Servers started. Tailing /dev/null to keep script alive."
tail -f /dev/null