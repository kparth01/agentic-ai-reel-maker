# 🎬 AI Reels Generator Agent (Fully Local)

Generate Instagram Reels / TikTok-style videos **end-to-end locally** using AI — from prompt → script → visuals → voice → subtitles → final video.

---

## 🚀 Overview

This project builds a **fully automated AI pipeline** that converts a simple text prompt into a **short-form vertical video (Reel)**.

### 💡 Example Flow

```
User Prompt
   ↓
LLM (Script + Scenes)
   ↓
Scene Planner
   ↓
Image Generation
   ↓
Voice Generation
   ↓
Subtitles
   ↓
Video Stitching
   ↓
Final Reel 🎬
```

---

## 🧠 Features

* ✅ Prompt → Script generation (LLM)
* 🎞️ Scene breakdown generation
* 🎨 AI-generated visuals (Stable Diffusion)
* 🎙️ Voiceover generation (TTS)
* 🎬 Video stitching (FFmpeg)
* 📱 Reels-ready format (9:16)


---

## ⚙️ Tech Stack

* Python 3.10+
* OpenAI (LLM)
* Diffusers (Stable Diffusion)
* Coqui TTS
* FFmpeg

---

## 📦 Installation

### 1. Create Environment (Recommended)

```bash
conda create -n python310 python=3.10
conda activate python310
```

---

### 2. Install Dependencies

```bash
pip install torch==2.2.2 \
            diffusers==0.25.0 \
            transformers==4.38.2 \
            huggingface_hub==0.19.4 \
            torchaudio \
            TTS \
            moviepy \
            pysrt
```

---

### 3. Install FFmpeg

```bash
brew install ffmpeg
```

---

## 🧪 Usage

### Step 1: Generate Script & Scenes

```json
reel_content: {
    "hook": "Unlock the secrets to smart investing in just 30 seconds!",
    "short_script": "Are you ready to make your money work for you? Investing doesn't have to be intimidating! Start by setting clear goals, whether it's saving for a house, retirement, or just growing your wealth. Diversify your portfolio to minimize risk – think stocks, bonds, and real estate! And remember, consistency is key. Regular investments can lead to significant growth over time. So, take that first step today and start your investment journey!",
    "scene_breakdown": [
        {"scene": "Close-up of a person looking at a computer screen with financial charts", "duration": "3 seconds"},
        {"scene": "Cut to a hand writing down financial goals on a notepad", "duration": "4 seconds"},
        {"scene": "Animation of a diversified portfolio with stocks, bonds, and real estate icons", "duration": "5 seconds"},
        {"scene": "Shot of a person dropping coins into a piggy bank", "duration": "4 seconds"},
        {"scene": "Fast-paced montage of people celebrating financial milestones", "duration": "6 seconds"},
        {"scene": "Text overlay: 'Start your investment journey today!' with upbeat music", "duration": "4 seconds"},
        {"scene": "Closing shot of a person smiling while looking at their growing investment app", "duration": "4 seconds"}
    ],
    "captions": "Ready to take control of your financial future? 💰 Investing can seem daunting, but with the right strategies, anyone can start! Set your goals, diversify your portfolio, and invest consistently. Your future self will thank you! #InvestSmart #WealthBuilding",
    "hashtags": ["#Investing", "#FinancialFreedom", "#WealthManagement", "#SmartInvesting", "#InvestmentTips"]
}
```

---

### Step 2: Generate Images

```python
images = create_images(scene_breakdown)
```

---

### Step 3: Generate Audio

```python
generate_audio(script)
```
---

### Step 4: Create Video

```python
create_video(image_data, audio_path)
```

---

## 🎬 FFmpeg Integration

### Example Command (Python)

```python
command = [
    "ffmpeg",
    "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", "images.txt",
    "-i", "audio.wav",
    "-vf", "scale=1080:1920",
    "-vsync", "vfr",
    "-pix_fmt", "yuv420p",
    "-c:v", "libx264",
    "-c:a", "aac",
    "-shortest",
    "output.mp4"
]
```

---

## 📁 Project Structure

```
reel-maker/
│
├── agents/
│   ├── script_generator.py
│   ├── image_generator.py
│   ├── audio_generator.py
│
├── outputs/
│   ├── scene_1.png
│   ├── voice.wav
│   ├── subtitles.srt
│   └── output.mp4
│
├── utils/
│   ├── ffmpeg_utils.py
│   └── subtitle_utils.py
│
└── main.py
```

---

## 🔥 Future Enhancements

* 🎥 Zoom / Pan (Ken Burns effect)
* 🎯 Word-by-word subtitles (viral style)
* 🎬 Scene transitions
* 🎵 Background music sync
* 📊 Auto content optimization (hooks, retention)

---

## 📌 Key Insight

This system does NOT generate real video frames.

👉 It creates:

> **AI-generated images + audio = video illusion**

Which is:

* Faster ⚡
* Fully local 💻
* Highly scalable 🚀
