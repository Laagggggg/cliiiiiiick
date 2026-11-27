---
name: film-discovery-sweep
description: Build an unbiased candidate pool for a genre ranking with quota checks for country, era, and obscurity.
---
# Discovery sweep
1. Seed from every prior list you have (all versions), then sweep: by country (US, UK, FR, ES, IT, DE/AT, Nordics, JP, KR, CN/HK, TH, ID, PH, IN, IR/Middle East, AR/MX/BR, Africa, AU/NZ), by decade (1920s-2020s), by subgenre (folk, cosmic, body, home-invasion, found-footage, psychological, creature, survival, occult, crime-horror), by festival (Sitges, Fantasia, Fantastic Fest, Bucheon, Gerardmer, Cannes Midnight, Sundance Midnight).
2. Quotas (hard): >=35% non-US, >=15% pre-1980, >=20% post-2015, >=10% films absent from every major canon list ("overlooked").
3. Include boundary cases deliberately (e.g., crime-heavy Memories of Murder, I Saw the Devil) so the eligibility gate is tested, not assumed.
4. Write `data/films.csv` (id,title,year,country). Specify cut/version where endings differ (e.g., The Descent UK cut).
5. Log what you searched and what you excluded and why.
