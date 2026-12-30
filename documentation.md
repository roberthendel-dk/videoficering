# Documentation: Video-værksted 1.2

[På dansk](dokumentation.md)

Open `index.html` in Chrome or Edge on a computer. The `lib` folder must be next to it. The app works offline.

## How to make a video

1. Choose the type of video, the format and the language.
2. Paste the article, and press "Copy prompt" if you want help from an AI service. Otherwise, write the script yourself. One line is one scene.
3. Press "Split into scenes".
4. Drag in photos and clips, or press "Choose files". Several files are shared out among the scenes that have no picture.
5. Click on the key part of each picture, zoom in as needed, and write the credit.
6. Press "Record", and record a voice-over for each scene. You can also skip the voice-over.
7. Press "Make video". The app first shows what you should check.

"Show an example" makes a fictional video for practice.

## Script

- Edited and moved lines keep their picture. If scenes will be removed, you are told first.
- "Check the number" means that a number in the script is not in the article. The app checks nothing else. You must read the script yourself.
- Do not paste confidential material into an AI service.

## Types of video

| Type | Length | For |
|---|---|---|
| News | 15-30 seconds | Quick summary |
| Explained | 45-90 seconds | Explainer with maps and graphics, for example |
| In depth | 2-4 minutes | Longer story with interview clips, for example |

The type controls the prompt and the recommended length. It does not make maps, graphics or animations. Make them in the sister tools and add them as pictures.

## Special scenes

Choose the type of scene at the top of the scene fields, or write it in the script:

```
NUMBER: 120 | There is room for 120 boats
QUOTE: We have looked forward to this for two years | Mette Måge, harbour master
CHAPTER: Part 1 | Why the harbour closed
CHAPTER: What happens now?
```

- **Big number** shows the number large with an explanation below. If you only write `NUMBER: There is room for 120 boats`, the app picks the first number. Check it.
- **Quote** shows the quote with name and title. The app does not check that the quote is exact.
- **Chapter** divides a longer video.
- A picture is optional and is made darker so that the text can be read.
- **Name tag:** Write name and title in an ordinary scene, for example on an interview clip. The tag stays on screen for the whole scene. If the clip continues in a new scene, write the name again if the tag should still be shown.

In Explained and In depth, the prompt asks the AI service to suggest special scenes where they help.

## Text appearance

There are four text styles: Box with edge, Line by line, White text without a box and Coloured box. Style and text size (70-140%) apply to the whole video. Long text is made smaller so that it is not cut off.

## Photos and clips

- Photos: JPG, PNG and WebP. HEIC only works if the browser can read it. Clips: MP4, MOV and WebM. If a clip cannot be read, save it as MP4 with H.264.
- Click or drag in the picture to move the frame, and use "Zoom" to crop closer. After a click, you can also zoom with the mouse wheel or with + and -. Each format remembers its own crop.
- A photo or clip can be used in several scenes. Choose it under "Use a picture or clip from the video again", or press "New scene with the same picture". The credit is shared, but each scene has its own crop and movement.
- "Show the whole picture" does not crop, but places the picture on a blurred or plain background.
- **Clips across several scenes:** Press "New scene where the clip continues". Picture and sound run on without a gap while the text changes. If the scene already fills the whole clip, it is split in two. The length can be changed in each scene.
- SVG graphics from the sister tools can be used as pictures and are shown whole.
- If the clip is shorter than the scene, the last frame stays on screen.

## Sound

- Silence before and after the voice-over is trimmed, and the volume is evened out between scenes.
- Clip sound is turned down when the scene has a voice-over. Music is turned down under both.
- No music is included. Only use music you have the right to use in online video.

## Two languages

DA and EN at the top change the language of the app. The language of the video is chosen in the panel and controls fixed words such as "Photo:" and "File photo:". "Make a Danish version" and "Make an English version" keep pictures and order. You write or paste the new text yourself, and the app does not hold both versions at once. Save the first one as a project.

## Saving

- The latest work is saved in the browser on the computer you use. It disappears if the browser data is deleted.
- "Save project" saves everything in one `.videoprojekt` file. This is your backup. It contains the original files with hidden information such as GPS, so only share it with people who may have that.
- The video and the still contain no hidden information from photos.
- "Save the appearance as my default" remembers colours, logo and credit for new videos. The logo is not in the repository.
- "Save subtitles" gives an SRT file for YouTube, Facebook and others.

## Limitations

- Firefox and Safari have not been tested. The app makes a small test file before each video and tells you if the browser cannot do it.
- Real clips from iPhone and Android, HDR clips and upload to social media have not been tested.
- You can edit text on a phone, but export from a phone has not been tested.
- Long videos take time. 90 seconds with ten photos and three clips took just over two minutes on a slow test machine.

## Test

`python3 tests/test.py` needs Playwright, Pillow, numpy, ffmpeg and Chrome. It makes its own test files.
