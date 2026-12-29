# Skill: avito-winter-tires

Trigger: user sends a photo of winter tires/wheels.

1. Ask only for missing facts: brand, model, width/profile/diameter, studded or not, qty, year, tread depth (mm), condition.
2. Save photo to inbox/<id>.jpg, run scripts/studio.py (studio background, saved to images/<id>.jpg).
3. Market research: search Avito/Drom/Auto.ru for same size+brand+condition in config city. Take median of 10+ listings, price = median * config.price_factor. Record range and sources in items/<id>.json.
4. Write title (<=50 chars) and description: condition, tread depth, year, size, qty, reason for sale, pickup/delivery. No false claims.
5. Show draft (photos, price, text) and WAIT for the user to say 'publish'.
6. On 'publish': commit items/<id>.json and images/<id>.jpg. GitHub Actions rebuilds feed/avito.xml and deploys to GitHub Pages.
7. Avito fetches the feed on schedule. Check report with scripts/report.py and tell the user about errors/moderation.
