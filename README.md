<div align="center">

<img src="assets/clipfinder_logo_512.png" width="100" alt="ClipFinder logo"/>

# ClipFinder

**Turn a stream into a set of clips, captions and social posts on Windows.**

[![Version](https://img.shields.io/badge/version-1.5.0.2-orange)](https://github.com/marsscumbags/clipfinder/releases)
[![Platform](https://img.shields.io/badge/platform-Windows-blue)](https://github.com/marsscumbags/clipfinder/releases)
![License](https://img.shields.io/badge/license-MIT-green)

[Download the latest Windows installer](https://github.com/marsscumbags/clipfinder/releases/latest) · [First launch](#first-launch) · [What's new](RELEASE_NOTES_v1.5.0.2.md) · [Report a bug](https://github.com/marsscumbags/clipfinder/issues)

</div>

## Start with a link or a video

Have a long VOD? **Clip Finder** uses the transcript to suggest highlights. Already know which moment you want? Go straight to **Story Edit**. Arrange clips, follow a speaker, choose a still and export both a square and a vertical edit from the same cuts.

![Story Edit showing two clips in playback order, a matching streamer banner and both export sizes](assets/screenshots/story-edit.png)

## Auto reaction and game stills

Turn on **Clipping mode → Auto reaction + game stills** in Story Edit or Downloader. The video plays above the banner. Below it, ClipFinder pairs a close-up of the streamer with a frame from the action just before the reaction.

<p align="center">
  <img src="assets/screenshots/reaction-square.jpg" width="49%" alt="Square export with a close-up of the bowler beside the scoreboard">
  <img src="assets/screenshots/reaction-vertical.jpg" width="27.55%" alt="TikTok export with the bowler above the scoreboard">
</p>

*The same bowling clip in both formats, using a simulated webcam inset.*

- **Instagram square** places the reaction on the left and the action on the right. **TikTok split** stacks the reaction above the action. Select both for two exports.
- **Webcam area** lets you draw the camera box if automatic detection misses it. ClipFinder looks for a sharp, well-lit face and limits enlargement to 5×. A tiny webcam can still look soft. If no usable pair is found, the regular still takes its place.
- To keep both views moving, turn off **Auto reaction + game stills** and choose **Gameplay Mode** for TikTok.

## First launch

1. Open [Releases](https://github.com/marsscumbags/clipfinder/releases/latest), download **ClipFinder-Setup.exe** and run it on Windows 10 or 11. The separate Python update file is for the built-in updater.
2. Decide whether you want cloud AI or local editing. **AI clip finding needs a provider key.** Local Whisper transcription and basic editing work without one.
3. Choose a destination folder. The first use of transcription or music removal may download models and additional tools. Allow space for those files, the source footage and your exports.

| What you want to do | How to set it up |
|---|---|
| Find highlights and plan edits using sampled video frames | [Create a Gemini key](https://aistudio.google.com/apikey). In **Settings → AI Provider API Keys**, paste it into **Gemini**, then choose **Save & Apply**. |
| Use another provider for Clip Finder | Choose [Groq](https://console.groq.com/keys) or [OpenRouter](https://openrouter.ai/keys) and save the key in its matching row. Quotas and model availability vary. |
| Use OpenAI, Claude or both | In **Settings → Premium AI**, enter the corresponding API keys, choose the provider and click **Save AI settings**. Use **Test access** to check the connection. In combined mode, OpenAI drafts and Claude reviews. |
| Edit locally without a key | Choose **Try Story Edit** in the guide or select **Whisper only** in Story Edit. For a simple trim without branding, turn off **Clipping mode**. |

Cloud features can send transcripts and sampled frames to your selected providers. Review provider pricing before enabling automatic processing. [OpenAI API usage is billed separately from ChatGPT](https://help.openai.com/en/articles/8156019-how-can-i-move-my-chatgpt-subscription-to-the-api). Keep keys, exported key files and cookies private.

<details>
<summary>Show the first-launch guide</summary>

Reopen it anytime with **How to use** in the top bar.

![First launch with the Get Gemini key, Open Settings and Try Story Edit buttons](assets/screenshots/first-run.png)

</details>

## Download and edit in one pass

Paste links into **Downloader**, one per line. Pick a save folder, check **Run Story Edit**, choose your formats and click **Download All**. To review the files first, use **Open in Story Edit** instead.

For Kick clips, ClipFinder attempts to match the channel with a banner. Add a PNG named after the channel to your banner folder, for example `iceposeidon.png`. Check the selected banner before running an unattended batch. If the match is missing, open Story Edit and choose the streamer manually.

![Downloader with Run Story Edit enabled, both layouts selected and optional preview](assets/screenshots/downloader.png)

## Make the edit

- **For a VOD**, choose **Clip Finder**, add a local file or link, and optionally describe the moment you want. Try “Find the reaction after the final round.” Click **Find Clips** and review the suggestions before exporting.
- **For a story in several parts**, use **Add clips**. The top item plays first. Move clips up or down and enable **Remove matching overlap** if consecutive recordings repeat footage. In Downloader, use the stitch option for three or more clips from one channel.
- **For branding**, select a banner folder and streamer. Type your handle, choose a logo image or turn the logo off.
- **For a plain video**, turn off Clipping mode. Choose landscape or vertical, then select automatic cuts, captions and post descriptions as needed.
- **For audio**, open Music settings or Censor settings. Both tools are optional in either mode. Check the finished audio before publishing.

| Export | Size | Layout |
|---|---|---|
| Instagram square | 1080 × 1080 | Video above a still or custom panel |
| TikTok · Regular IRL | 1080 × 1920 | Speaker-focused video above a still |
| TikTok · Video/Game Chat | 1080 × 1920 | Left and right halves stacked vertically |
| TikTok · Gameplay | 1080 × 1920 | Webcam above the full game with a banner between them |
| TikTok · Auto switch | 1080 × 1920 | Switches between stacked and IRL layouts as the scene changes |

**Preview before export** opens a 15 fps preview. On IRL footage, click a person in the source to hold focus until the next change or cut. Right-click to pick and frame a still. Reset focus or restore the still if needed. **Export now** approves the edit. Leave both preview and caption review off for unattended exports.

## Fix captions

When Whisper gets a name wrong, fix it once and check the match count before applying it. Corrections run locally and use no API credits.

![Fix captions showing two matches for a misspelled name, the selected line and the Undo button](assets/screenshots/fix-captions.png)

1. **Open the editor.** Check **Review captions before export** in Story Edit or Downloader to pause for corrections. It starts off. If you also enable TikTok preview, captions come first. You can still click **Fix captions** manually in the preview.
2. **Describe one correction.** Try “It’s Claude, not Claddede”, “replace Ice Poseidon with Ice” or “remove um”. Matching ignores capitalization and looks for whole words or phrases.
3. **Choose the scope.** Leave **All lines in this edit** checked to fix every match, or uncheck it and select a line. Click **Apply fix**. To rewrite a line yourself, select it, edit the text below the list and click **Update line**. Use **Undo** to reverse a change.
4. **Review and export.** In TikTok preview, click **Save captions** to see the correction, then **Export now**. When you export both formats, both videos use the edited captions.

Already exported? In the same Story Edit session, choose **Fix captions → Save captions → Export changes**. ClipFinder reuses the transcript and keeps your focus and still choices if the cuts, still time, layout and panel remain unchanged. The new export leaves the previous file intact.

Caption edits affect on-screen text. They do not rewrite social posts or change the original audio.

## Write posts and make thumbnails

**Post Studio** turns a transcript or a description into editable drafts for TikTok, Instagram, YouTube Shorts and X. Use its **Transcript** tab to transcribe a video, then check names and quotes before copying your drafts. Story Edit and Post Studio now use the setup, quotes and reaction to tailor each platform’s draft. Story Edit keeps the on-video headline short and adds a mood emoji. Windows exports support color emoji in captions, handles and headlines.

![Post Studio with a sample bowling clip and editable social drafts](assets/screenshots/post-studio.png)

**Photo Studio** combines Thumbnail Generator, Thumbnails and Studio. Choose one to four images, pick a layout and enter a headline. Save a 1280 × 720 thumbnail or send a lower panel to Story Edit.

<details>
<summary>See Clip Finder and Photo Studio</summary>

![Clip Finder with a local video selected](assets/screenshots/clip-finder.png)

![Photo Studio with local thumbnail controls](assets/screenshots/photo-studio.png)

</details>

## Help and updates

- **Missing banner?** Open the banner folder in Story Edit and check the channel name. Turn off Clipping mode for an unbranded export.
- **Wrong speaker or webcam?** Check the TikTok preview for IRL clips. In Gameplay Mode, use **Webcam area** to draw the camera rectangle if detection misses it.
- **Missing components?** Open Settings to check installed packages and updates. A GPU is optional. Larger Whisper models require more memory.
- **Updating an older installation?** Use the in-app updater or run the latest Windows installer. See the [changelog](CHANGELOG.md) and [build instructions](tools/README.md).

---


## Follow MarsScumbags

| Platform | Link |
|----------|------|
| 𝕏 Twitter | [@MarsScumbags](https://x.com/MarsScumbags) |
| TikTok | [@marsscumbags](https://tiktok.com/@marsscumbags) |
| YouTube | [@MarsScumbags](https://youtube.com/@MarsScumbags) |
| Instagram | [@marsscumbags](https://instagram.com/marsscumbags) |
| All links | [linktr.ee/marsscumbags](https://linktr.ee/marsscumbags) |

---

*ClipFinder is built for the streaming drama community. If it helps your channel, give a follow — that's all the payment needed.* 🔥
