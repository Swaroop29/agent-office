# Portfolio website (optional)

For people who have no portfolio. Never hold up the job search for it: carry on with the other steps while they decide.

## Offer it once
Say, in your own words: "You don't have a portfolio. I can make you a one-page website from your resume. You'd check it first, and putting it online takes a few minutes: you drag one file onto a web page and sign in. Want it?" In fields where employers rarely ask for one, say it is a nice extra, not a must. If they say no, note it on **My agent rules** and don't ask again.

## Build it
1. Use https://github.com/Swaroop29/streaming-portfolio. Download it, read its `AGENTS.md` and follow it. The person needs no GitHub account.
2. Keep `theme: "netflix"`. It is the only design to use for now, so skip the "Choose the design" step.
3. Use only facts from their resume, their **Profile** page and links they gave you. Rename the sections to suit their job. Remove all the sample person's details. No invented numbers, employers or awards.
4. Leave out phone number, home address, pay, visa status and anything about patients, clients or pupils, unless the person asks for it and may share it. The page will be public.
5. Run the build, check and tests, then `npm run single`. Show them the page and fix what they want changed.
6. Can't run code in this product? Say so. Offer a Portfolio page in their Notion, which they can share from Notion's own Share menu, or tell them which AI products can build the website.

## Put it online
Ask: "Do you want a public link now, or keep it private for the moment?" Nothing goes public until they say yes.
1. **Default: Vercel.** Give them `publish.zip`. They open https://vercel.com/drop, drag the file in and get a link. Without an account the link is temporary, so they should press **Claim Project** and sign in to keep it. They do the sign-in themselves.
2. **Just to look, or to send to one person:** if this product can publish a private page (for example a Claude artifact), publish it there. For job applications, the Vercel link looks more professional.

Then open the link and check it. Set `site.url` to it, build again, and have them drop the new file on the same project in their Vercel dashboard.

Save on their **Profile** page: the portfolio link, and where `profile.js` is kept. Store `profile.js` in their own Drive or Notion, because it is needed for every update. Add the link to their resume if they agree.

## When they give new information
New job, project, certificate, result, link, or a new resume:
1. Update **Profile** first.
2. Ask one question: "Shall I update your portfolio and resume with this too?" Group several changes into one question. Don't change either without a yes.
3. If yes, edit the saved `profile.js`, build, check, and show them what changed.
4. To publish, they drop the new `publish.zip` onto the **existing project in their Vercel dashboard**, which keeps the same link. Dropping it on vercel.com/drop again would create a second site with a different link.
5. Save the new `profile.js` and note the date on **Profile**.

Scheduled agents never change the portfolio. If one notices that it is out of date, it says so in the stand-up.
