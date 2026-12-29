# Hiraizumi LINE

A team prototype for bringing local information to residents of Hiraizumi, Iwate, Japan, through the LINE messaging app.

平泉町の広報や暮らしの情報に、普段使っているLINEからアクセスできるようにする共同開発の試作です。

## What residents would see

A six-button menu opens pages for public health updates, the town newsletter, healthcare, disaster preparedness, the town website, and waste collection. Two separate scripts explore sending updates directly to subscribers.

<img src="image.png" width="520" alt="Japanese LINE rich menu with six illustrated buttons for local services">

## From a town notice to a LINE message

| Component | What the code does |
| --- | --- |
| [Rich menu](Hiraizumi_lineapp.py) | Maps six tap areas to town pages, uploads the artwork, and sets the default menu. |
| [Town updates](website_update.py) | Reads the first highlighted item on the town website, checks its publication date, and broadcasts its title and link if dated today. |
| [Weather notices](emergency_info.py) | Looks up Hiraizumi in the Iwate weather table and checks for a warning before broadcasting. |
| [Webhook example](sample.py) | Uses Flask to verify LINE webhook signatures and echo text messages. Includes a push-message test route. |

## Development notes

The 2022 prototype uses Python, Requests, Beautiful Soup, Flask, and the LINE Messaging API. Start with [the dependency list](pyproject.toml) and [environment variable names](.env.example). Keep real credentials in a local `.env` file.

**Use a dedicated test channel only.** Running or importing the menu script changes the channel's default menu. The two notification scripts can send real broadcasts, and repeat runs can send duplicates. The sample app logs webhook bodies and should stay off the public internet.

The scrapers depend on the original page layouts. Verify the URLs, selectors, dates, and messages against test data before experimenting. This project is an archive, not an official emergency alert service.
