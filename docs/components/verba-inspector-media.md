# Verba screens

The project gallery opens on the public landing page and flips to Explore. The desk monitor opens on the dashboard, with tabs for all three product views. The server opens a separate snapshot of the public status page. Every image opens at its original resolution from the inspector.

| Screen | Source and what the image shows |
| --- | --- |
| Landing | Signed-out [Verba](https://verba.ink/) in Chrome. The sunset illustration, signup panel, navigation and news card are all part of the published site. |
| Dashboard | The owner’s compiled Next.js dashboard, rendered locally with an empty demo account. The “Made by You” lunar carousel, character-creation button and public character cards are the product’s own components. |
| Explore | The same build’s Explore route displays recommendations, featured characters and illustrated starter scenes. The local browser rendered a curated selection of real public character records and their published images from [Verba’s public directory API](https://verba.ink/api/verbs/public). The Scenes row uses the product’s bundled artwork. |
| Status | Signed-out [Verba Status](https://status.verba.ink/) with Core Services expanded. The reports and dates are a December 2026 snapshot. The infrastructure inspector also links to the live service. |

## Capture and delivery

Chrome rendered each complete frame at 1920 × 1080 CSS pixels and device scale 1. Both image sizes preserve the entire viewport. The full WebPs are 1920 × 1080 and their 960 × 540 copies are downsampled exports. Each image links to the 1920-pixel version so phone readers can zoom in.

Dashboard and Explore were rendered from the local Verba frontend’s prebuilt HTML, JS, CSS and fonts. Browser routing provided the isolated demo account and a curated read-only public catalogue. The account label “Portfolio demo” is visible in the product. The directory selection is illustrative, and its displayed character data came from the public service. The dashboard contains no private account details. These views were captured in December 2026 and can differ from a signed-in visitor’s personalized feed.

All eight delivery files are in `public/assets/verba-screens/`. The source of truth for their dimensions, paths and text alternatives is [data.ts](../../src/data.ts).
