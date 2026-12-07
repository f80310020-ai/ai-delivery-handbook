#!/bin/bash
cd "$(dirname "$0")" || exit 1
PORT=5180
lsof -ti:$PORT | xargs kill -9 2>/dev/null
echo "启动中，浏览器会自动打开：http://localhost:$PORT/"
echo "关闭这个窗口即停止服务。"
( sleep 2; open "http://localhost:$PORT/" ) &
python3 -m http.server $PORT
