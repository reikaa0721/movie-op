[在线观看 / WATCH](https://sunrise-zero-2099.vercel.app)

# 第零次日出　/　SUNRISE ZERO

![Key art](site/poster.jpg)

一封只在黑暗里显字的信。一次必须忘掉爱人才能看到的日出。

[高清 MP4](https://raw.githubusercontent.com/reikaa0721/movie-op/sunrise-media/Sunrise-Zero-1080p.mp4) · [轻量 MP4](site/sunrise.mp4) · [原声与分轨](https://github.com/reikaa0721/movie-op/tree/sunrise-media/music) · [制作手记](docs/README.md) · [逐镜分镜](docs/shots.md) · [QC](docs/test.md)

## 本地制作

在 Debian 13、Python 3.12、FFmpeg 7、Node 22+ 环境中运行。需要系统有 FFmpeg 的 libx264 和 AAC、fonts-noto-cjk、libgl1、curl。字库安装路径见 op/film.py 的 fonts 常量。无需 GPU 或密钥。低内存机器建议先分步运行音乐与预览。

```sh
git clone --branch sunrise-zero --single-branch https://github.com/reikaa0721/movie-op.git
cd movie-op
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m op setup
sha256sum -c samples.sha256
python -m op music
python -m op render --preset preview
python -m op render --shot 24
python -m op render --preset review
python -m op render --preset final --resume
python -m op verify
python -m op.audit
```

首次下载约 20 MB FluidR3 采样。因上游托管于 GitHub Pages，若散列变化，请先核查来源。原始采样未随代码分发。音乐从固定随机种子重新生成。MIDI 用于查看音符，力度、效果器、采样器、拟音与混音自动化以 Python 为准。生成 WAV 为 48 kHz、立体声、24 位。out/mix.wav 是纯器乐，out/master.wav 加入音效与总线处理。分轨是母带处理前的版本，保留了电平余量，直接相加不等于成片。

离线渲染按连续的 300 帧分段，输出在 out/。preview、review、final 宽度分别为 640、960、1920。中断后可用 --resume 跳过已完成的段。改过绘图代码请去掉 --resume 以免沿用旧画面。镜头编号从 1 起，同目录渲染任务应串行运行。按帧绘制矢量图形，不依赖播放器帧率。不同字库或编码器版本会改变位流。

## 网站

仓库已包含播放所需的静态文件。npm run build 复制到 dist/。在本地复现网站媒体文件可运行：

```sh
python -m op.art
ffmpeg -y -i out/final.mp4 -vf scale=960:540 -c:v libx264 -threads 2 -preset veryfast -crf 19 -c:a copy -movflags +faststart site/sunrise.mp4
ffmpeg -y -i out/master.wav -c:a aac -b:a 256k site/score.m4a
npm run build
python -m pip install -r requirements-test.txt
python serve.py
# 另一终端，需有 /usr/bin/chromium
python check_site.py
```

播放器使用原生控件、键盘与全屏。影片含短促高反差切换，光敏观众请谨慎观看。
