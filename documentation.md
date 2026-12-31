# Documentation: Video-værksted 1.9

[På dansk](dokumentation.md)

Open `index.html` in Chrome or Edge on a computer. The `lib` folder must be next to it. The app works offline. Only the transcription of speech needs the internet, the first time it is used, and it only works on the website.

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

## Templates

Under "Templates", you can choose between nine ready-made looks: Classic, Split screen, Banner, Word by word, Documentary, Magazine, Poster, Calm and Telegram. The small pictures show your own scene in the chosen format. A template changes shape, typeface and movement, but not colours, logo or content. Your own placements are reset, and your own typeface is kept. Afterwards, you can change everything and save it as your own layout.

With the split screen, picture and text are apart. Scenes without text on screen fill the whole picture.

## All formats at once

"Make video in all three formats" makes 9:16, 1:1 and 16:9 one after the other. Check the crop in each format first. The browser may ask whether the page may download several files. If you did not get one of them, you can get it again in the window afterwards.

## Movement

- **How the text appears:** slides in, fades in, rises, pops, word by word, typed as on a typewriter, or is there at once. It can also fade out again. The whole text is always visible before half of the scene has passed.
- **Change between scenes:** soft transition, cut, push, wipe, zoom or through the edge colour. A clip that continues in the next scene gets no transition.
- "See the movement" plays the selected scene.

In big numbers, quotes and chapters, the text appears line by line when you have chosen word by word or typewriter. The text on the end screen has its own movement.

## Text appearance

There are six text styles: Box with edge, Line by line, White text without a box, Coloured box, Full-width banner and Split. Style and text size (70-140%) apply to the whole video. Long text is made smaller so that it is not cut off.

## Your own layout

Press "Adjust layout" below the video. Drag text, name tag, credit, label and logo into place, or select an element and use the arrow keys (Shift gives larger steps). The elements snap to the centre and the safe edges.

- The placement applies to all ordinary scenes in the chosen format. "Use in the other formats too" copies it. Big numbers, quotes and chapters always stay in the middle, but follow alignment, typeface and size.
- In 9:16, the app warns you if something is placed where social media have buttons.
- You can also change alignment, maximum text width, rounded corners, logo size and typeface. Your own typeface can be TTF, OTF or WOFF. Only use a typeface you have the right to use, because it is included in the project file.
- "Save layout" saves everything under a name in the browser, including colours, text style and end screen. To give the layout to a colleague, press "Save as file" and send the file. The colleague presses "Open layout file" or drags it into the window. Logo and your own typeface are included, but not your credit.
- "Show the line in the edge colour by the text" turns the line on and off in all text styles, special scenes and name tags. The line on the end screen has its own check box.

## End screen

Click "End screen" last in the row of scenes. You can change the text, the line below, credit, background, alignment, size, line and length. The background can be a colour or a photo. "Adjust layout" moves the parts separately.

## AI clients

Choose a client above "Copy prompt": ChatGPT, Claude, Google Gemini, Microsoft Copilot, Perplexity or Mistral Le Chat. The task is the same, but each prompt asks the client not to do what it might otherwise do, such as searching the web or answering in a separate document. You can paste the whole answer. The app finds the code block and removes source numbers.

## Photos and clips

- Photos: JPG, PNG and WebP. HEIC only works if the browser can read it. Clips: MP4, MOV and WebM. If a clip cannot be read, save it as MP4 with H.264.
- Click or drag in the picture to move the frame, and use "Zoom" to crop closer. After a click, you can also zoom with the mouse wheel or with + and -. Each format remembers its own crop.
- A photo or clip can be used in several scenes. Choose it under "Use a picture or clip from the video again", or press "New scene with the same picture". The credit is shared, but each scene has its own crop and movement.
- "Show the whole picture" does not crop, but places the picture on a blurred or plain background.
- **Clips across several scenes:** Press "New scene where the clip continues". Picture and sound run on without a gap while the text changes. If the scene already fills the whole clip, it is split in two. The length can be changed in each scene.
- **Divide a clip into scenes:** Press "Divide the clip into scenes". The app finds shot changes and pauses in the speech, and shows a suggestion with small pictures. Choose what to divide by, and how many scenes you want. If you have already written a script, the parts are placed in the next scenes that have no picture. Soft transitions in the clip are not found, and the app does not know what is being said. A pause may therefore be in the middle of a sentence.
- Scenes without text stay when you press "Split into scenes" at the script.
- **One clip for the whole video:** Add the clip, and press "Spread the clip across the scenes". The app divides it by how long the text or voice-over in each scene takes. Choose all scenes or only some of them. Press again if you change the texts. If the clip is too short, the last frame stands still at the end.
- **Clip sound** can be turned off in a single scene or on all clips at once.
- SVG graphics from the sister tools can be used as pictures and are shown whole.
- **Length of all scenes** sets the same length for all scenes at once and replaces their own lengths. Afterwards, you can give single scenes their own. If a scene has a longer voice-over, it lasts as long as the voice-over. If a clip is divided by shot changes, a common length moves the cuts.
- The credit says "Video:" or "File video:" on clips and "Photo:" or "File photo:" on photos. Both can also be an illustration or a graphic.
- If the clip is shorter than the scene, the last frame stays on screen.

## Sound

- Silence before and after the voice-over is trimmed, and the volume is evened out between scenes.
- Clip sound is turned down when the scene has a voice-over. Music is turned down under both.
- No music is included. Only use music you have the right to use in online video.

## Blur and point

Choose a scene with a picture or a clip. Under "Blur and point" you can choose **Blur**, **Arrow**, **Circle** or **Spotlight**. Drag the area into place in the large preview, and drag the white square to resize it.

- **Blur** belongs to the file. If you use the picture in several scenes or on the end card, it is blurred everywhere. Arrows, circles and spotlights belong to the individual scene.
- **Use a solid area for number plates and text.** In some cases, blurring can give a hint of what is behind it. A solid area cannot.
- Make the area generously large. A face can also be recognised by hair, clothes, voice and surroundings.
- **Clips:** Move the area at another time, and it follows in between. "Follow the subject from here" does the work for you and tells you if the subject is lost, for example when someone walks in front. Correct the area there, and follow again.
- **Always watch the whole clip before you share it.** The automatic following can be wrong without noticing.
- **The project file contains the original without blurring.** The finished video, the still and the subtitle file do not. The cropping area and the small pictures on the left also show the original, but only to you.
- "Appears after" and "Disappears after" control when an arrow, circle or spotlight is shown in the scene.
- Keyboard: The arrow keys move, Shift makes the step bigger, + and - resize, and Delete removes.
- There can be 12 blurred areas on a file and eight arrows, circles and spotlights in a scene. In scenes with big numbers, quotes and chapters, only the blurring works.

## Transcript and subtitles

The app can write down what is said in Danish in a clip or an audio file, and turn it into scenes with subtitles.

1. Add the clip or audio file, and press "Write down what is said". The first time, the browser downloads about 165 MB. The sound stays on your computer.
2. Press the time next to a line to hear it. Correct the text directly in the field.
3. Tick the lines you want to use, and press "Make scenes".

- **Listen to everything you use.** In our trials with Danish read aloud and speeches from the Danish parliament, about one word in ten was wrong. Noise, dialects, names and people far from the microphone give more errors. "Listen for" only finds some of them. Never quote directly from the transcript.
- A line without text means there is sound that was not understood. Listen, and write it yourself.
- **Word list:** Write names and difficult words, one on each line. The app suggests corrections, which you approve with a click. The word is then corrected in the whole transcript. The list is saved in the browser.
- "Remove øh and repetitions" only changes the text, not the sound. Untick it to get everything back. Your own corrections stay.
- Lines that follow each other become one continuous recording. If you skip lines, there is a cut.
- Clips show the person while the text changes. A pure audio file runs on across the scenes, and you choose photos for them.
- The app cannot tell the speakers apart. Select the answers yourself, and leave out the questions.
- The transcript is saved in the project and can be saved as a text file. The sound can last 30 minutes at most.
- If you make an English version, the Danish sound stays in the scenes, and you write the English text yourself.

The speech recognition is [ekko-v1-tiny](https://huggingface.co/RyeAI/ekko-v1-tiny), and the punctuation is [ekko-pnc](https://huggingface.co/RyeAI/ekko-pnc), both from RyeAI. They have their own terms, including those of CoRal and FTSpeech, which they were trained on. Among other things, the CoRal terms require machine-generated content to be labelled as machine-generated when it is shared. This does not apply to subtitles you have checked and corrected yourselves. Subtitles straight from the machine must be labelled. Read the terms before regular use in the newsroom.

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
- The transcript only understands Danish. A recording of just under four minutes took about 45 seconds on a slow test machine.
- Long videos take time. 90 seconds with ten photos and three clips took just over two minutes on a slow test machine.

## Test

`python3 tests/test.py` needs Playwright, Pillow, numpy, ffmpeg and Chrome. It makes its own test files. If the speech recognition models are in a folder together with `proeve.wav` and `proeve.txt`, `TALE=folder python3 tests/test.py` also tests the real recognition.
