#!/bin/bash
npm --prefix frontend install &
npm --prefix backend install &
wait
npm --prefix backend run dev &
npm --prefix frontend run dev &
sleep 2 && open http://localhost:5173