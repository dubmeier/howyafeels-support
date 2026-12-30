# AGENTS.md

The public website of How Ya Feels? (https://www.howyafeels.com). Read `README.md` first for the layout, the link rules between the marketing and support sides, and hosting. This repository is public: internal research, plans and people's private details never go here.

## Our story

Why this app exists. This is the refined version of Dave's draft (2026-12-28), told by both of them, Dave and Jess, as Dave asked. Reuse it as it stands, and don't add to it.

> We're Jess and Dave, married, and partners in life. How Ya Feels? was Jess's idea. Dave built it as an act of love.
>
> Jess has severe arthritis. It's so severe that three of her fingers have been fused. And she definitely feels the weather in them. So she dreamed up How Ya Feels? She even bought the domain.
>
> She wanted an app she could tap when her fingers had those bad "feels." It would learn from her taps, then give her a heads-up when more might be on the way.
>
> Dave wanted to make her dream real, and to learn the newest ways of building software with AI. Doing both at once led to a very early version to see if the idea could work. For Jess, it sure did.
>
> We did some research. Many more people, with different bodies and different feels, might find this useful too. So we decided to make How Ya Feels? a real app. Luckily, Dave knows enough to be slightly dangerous. That comes from an entire career in software, most recently as VP of Engineering for the Developer Platform at Adobe.
>
> From the start, we've put privacy, security and people first. Your logs are stored on your phone, and the model that learns you runs there too. We never see either one, unless you choose to share them to help improve the forecasts. No ads. No selling your data. No silly news in your weather.
>
> Please use it, and tell us what would make it work better for you. This is a mission of love for us.
>
> Dave and Jess

### What the story means for the work

- Build for someone whose hands hurt: few taps, large targets, plain words.
- Privacy is a founding promise. Before a change sends anything new off the phone, ask Dave and update the privacy policy.
- No ads, no selling data, no news feed.

### When you tell the story

- First names only, "Dave and Jess", in everything we put out: website, app, store listing, posts, videos, outreach (Dave, 2026-12-30). No last names in page titles, descriptions, `llms.txt` or image text either.
- "For Jess, it sure did" is one person's experience. Keep "Jess is one person, and this is our story, not a study" near it, and never turn it into a promise for others.
- Never write "we never see your logs" without "unless you choose to share them". People can turn on Help improve forecasts in Settings, which sends us an encrypted copy.
- Say no more about Jess's health than the text above. Ask Dave before using a quote from Jess, a new detail or any photo other than the wedding photo Dave chose for the story page (`assets/dave-and-jess.jpg` in the website repository). Remove a photo's location data before it goes online.
- Adobe is where Dave worked. Never imply that Adobe backs the app.

The page is `story/index.html`. When its wording changes, change it here too, and in `AGENTS.md` of the private app repository.
