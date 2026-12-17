# Direct for Android

You open Instagram to reply to a friend. A few minutes later, you’re watching someone eat a $1,000 burger.

Direct takes you straight to your messages.

![Before and after. Instagram shows a full-screen burger Reel with two unread messages. Direct opens to those conversations.](screens/before-after.png)

[Full-screen Reel](screens/reels-before.png) · [Direct inbox](screens/inbox-after.png)

This unofficial Android customization keeps the main screen on Messages when you open or return to the app. Pressing Back from the inbox leaves the app. You can still watch a video a friend sends in a chat.

## Still on for seven?

[Explore the 52-second motion graphic](motion/). The film follows one fictional message through a detour involving a giant burger, spinning pizza dough and a dessert tasting. It uses short excerpts from [three real Instagram Reels](motion/SOURCES.md). The clock shows a scripted example.

## The same inbox with more room

Removing Notes and the bottom tabs makes room for three more full conversations in this example. Story rings are gone, and the red account and filter dots turn white. Blue dots still mark unread chats.

![Before and after. The same inbox shows six full conversations in Instagram and nine in Direct.](screens/inbox.png)

[Instagram inbox](screens/inbox-before.png) · [Direct inbox](screens/inbox-after.png)

## Chat details

Tap a name to get to files, links and conversation settings. The Profile shortcut and Story ring are gone. Tapping a photo in the inbox opens the conversation.

![Before and after. Direct keeps Search, Mute, Add, files and shared media while removing the Profile button.](screens/details.png)

[Instagram details](screens/details-before.png) · [Direct details](screens/details-after.png)

## About the mockups

In the static mockups, all people, photos and the burger Reel are AI-generated. The names, handles, messages and engagement counts are fictional. No private inbox screenshots were used. The first comparison illustrates returning to an open Reel. What you see in Instagram depends on your previous activity and app version.

This repository contains the mockups and their design source. It has no app installer or Instagram source code. This project is independent of Instagram and Meta.

## Recreate the images

Install Python 3.9 or later and the librsvg command line tool `rsvg-convert`. Run the following in the project directory.

```sh
python3 render.py
```

[The drawing script](render.py) uses inline SVG and the two local JPEGs in [assets](assets/). It reads no account or phone data and makes no network requests. Change `CHATS` to customize the examples. Font metrics may vary by system.
