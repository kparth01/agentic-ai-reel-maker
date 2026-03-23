from diffusers import StableDiffusionPipeline
import torch
import os
import subprocess
from TTS.api import TTS

class image_generator():

    def create_img(self, scene_breakdown):
        pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5")
        pipe = pipe.to("mps")  # for Mac

        os.makedirs("outputs", exist_ok=True)

        negative_prompt = "blurry, distorted, low quality, bad anatomy, deformed hands, ugly, text, watermark"


        # prompt = "Young woman in a cozy coffee shop, natural window lighting, wearing a cream knit sweater, holding a ceramic mug, soft bokeh background with warm ambient lights, candid moment, shot on 35mm film" # scene["scene"]
        # print(f"Generating image for scene {1}: {prompt}")
        # image = pipe(prompt).images[0]
        # file_path = f"outputs/scene_{1}.png"
        # image.save(file_path)

        for i, scene in enumerate(scene_breakdown):
            prompt = scene["scene"]
            print(f"Generating image for scene {i+1}: {prompt}")
            image = pipe(prompt, 
                        negative_prompt=negative_prompt,
                        num_inference_steps=50,
                        guidance_scale=7.5,
                        height=512,
                        width=512).images[0]
            file_path = f"outputs/scene_{i+1}.png"
            image.save(file_path)
            
    def generate_voice(self, short_script):
        tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")
        ttf = tts.tts_to_file(text=short_script, file_path="outputs/voice.wav")
        return ttf

    def seconds_to_srt_time(self, seconds):
        hrs = seconds // 3600
        mins = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hrs:02}:{mins:02}:{secs:02},000"


    def generate_srt(self, script, output_file="outputs/subtitles.srt"):
        sentences = [s.strip() for s in script.split('.') if s.strip()]

        duration_per_line = 3  # seconds per subtitle (adjust if needed)

        current_time = 0

        with open(output_file, "w") as f:
            for i, sentence in enumerate(sentences, start=1):
                start = self.seconds_to_srt_time(current_time)
                end = self.seconds_to_srt_time(current_time + duration_per_line)

                f.write(f"{i}\n")
                f.write(f"{start} --> {end}\n")
                f.write(f"{sentence}\n\n")

                current_time += duration_per_line

        print(f"✅ SRT created: {output_file}")

    def create_video(self, image_data, 
                     output_file="output.mp4", 
                     audio_file="outputs/voice.wav",
                     subtitiles="subtitles.srt"):
        # Step 1: Create FFmpeg input file
        with open("images.txt", "w") as f:
            for item in image_data:
                f.write(f"file '{item['path']}'\n")
                f.write(f"duration {item['duration']}\n")

            # IMPORTANT: repeat last image
            f.write(f"file '{image_data[-1]['path']}'\n")

        # Step 2: Run FFmpeg
        command = [
            "ffmpeg",
            "-y",  # overwrite output if exists
            "-f", "concat",
            "-safe", "0",
            "-i", "images.txt",
            "-i", audio_file, 
            "-vf", "scale=1080:1920",  # vertical format for reels
            "-vsync", "vfr",
            "-pix_fmt", "yuv420p",
            output_file
        ]

        subprocess.run(command, check=True)

        print(f"✅ Video created: {output_file}")

if __name__ == "__main__":
    img_gen = image_generator()
    img_gen.create_img(scene_breakdown=None)