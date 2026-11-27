# V5 Source Sweep Protocol

Goal: >= 70 DISTINCT real sources for your batch of 6 films (>= 11 per film). Use WebSearch (mode standard) and, where useful, the web-fetch agent or WebFetch if you have it.

## Rules
- Record ONLY URLs that actually appeared in your search results or that you fetched. Never invent a URL, publisher, or quote.
- One row per (source, film). The same article syndicated on two domains counts once (keep the original).
- Per film, aim for a mix: >= 3 contemporary-or-retrospective reviews, >= 2 DISSENTING or mixed takes (search "overrated", "flawed", "disappointing", original-release pans), >= 1 non-English source where one exists (search in the film's language or Spanish/French/Korean/Japanese/German press), >= 1 essay/academic/Criterion/BFI-type analysis, >= 1 audience-facing source (Letterboxd page, IMDb, forum, audience poll).
- stance = positive | mixed | negative (the source's overall verdict on the film's quality).
- verified = fetched (you read the page) | snippet (you only saw the search result text).
- domains = which quality domains the claim speaks to, from S suspense, F fear, N narrative, C characters/acting, A audiovisual, D direction, O originality/themes, P persistence/rewatch (semicolon-separated).
- claim: <= 20 words paraphrasing the source's key judgment (no commas; use semicolons).

## Output
Write CSV to the path given, header exactly:
film_id,title,url,publisher,source_type,language,stance,verified,domains,claim
source_type in: review | retrospective | essay | academic | poll_list | audience | interview | news
