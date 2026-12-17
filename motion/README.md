# Still on for seven?

Leo is waiting for a message. The search grid has other ideas.

This 52-second vertical film compares two ways of sending the same message. The Instagram route includes a four-minute detour through three real food Reels, shown in fast forward on the example clock. Then comes a trip through Leo’s profile, the message and a Story. The Direct route goes from the inbox to the conversation.

The clock is an illustration. The 4:24 includes the Story after sending. Direct takes 0:07 in the scene. The script uses fictional people, conversations and app screens.

## Project files

[English subtitles](Direct.en.srt) · [Voiceover script](lines.json) · [Footage and credits](SOURCES.md) · [Remotion composition](film.jsx) · [Audio and captions](sound.py)

## Cloud rendering

The manual workflows use GitHub-hosted Linux runners. They require read access to repository contents and workflow artifacts.

1. Run **Prepare the Direct film** to generate narration and prepare excerpts. Review the credited sources and permissions before distributing an edit. Public post availability may change.
2. Run **Render Direct** with the preparation run ID. The four parallel jobs each render 390 consecutive frames at 1080 × 1920 and 30 fps. Use the same preparation run for every part. The contact sheets show one frame per second.
3. Run **Finish Direct** with the preparation and render run IDs. This joins the parts, mixes the voice with the score and tap sounds, writes English captions, checks all 1,560 frames and exports a verification report with file hashes.

The final artifact includes the H.264 video, subtitles, a report and a visual check of the frame boundaries. Temporary workflow assets expire.
