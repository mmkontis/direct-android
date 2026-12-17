# Direct for Android

An unofficial design study for people who open Instagram to reply to a message and end up watching Reels.

Direct opens to Messages and returns there when you reopen the app. Pressing Back from the inbox leaves the app. You can still watch a video a friend sends in a chat.

## Inbox

The same conversations appear in the same order. Removing Notes and the bottom tabs makes room for three more full conversations in this example. Story rings are gone, and the red account and filter dots turn white. Blue dots still mark unread chats.

![Before and after. Six full conversations in Instagram and nine in Direct, with the Notes row and bottom tabs removed.](screens/inbox.png)

[Instagram inbox](screens/inbox-before.png) · [Direct inbox](screens/inbox-after.png)

## Chat details

Tap a name to get to files, links and conversation settings. The Profile shortcut and Story ring are gone. Tapping a photo in the inbox opens the conversation.

![Before and after. Direct keeps Search, Mute, Add, files and shared media while removing the Profile button.](screens/details.png)

[Instagram details](screens/details-before.png) · [Direct details](screens/details-after.png)

## About the images

These are illustrated mockups. All names, handles, messages, avatars and shared media are fictional. The layouts illustrate a personal Android customization and can differ from a live screen.

This repository contains the six PNGs and their drawing script. It has no app installer or Instagram source code. This project is independent of Instagram and Meta.

## Recreate the images

Install Python 3.9 or later and the librsvg command line tool `rsvg-convert`. Run the following in the project directory.

```sh
python3 render.py
```

The script draws the screens locally using inline SVG. It reads no account or phone data and makes no network requests. Change `CHATS` or `ART` in [render.py](render.py) to customize the examples. Font metrics may vary by system.
