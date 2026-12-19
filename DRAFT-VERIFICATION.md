# Resource verification status

Muse reported live review of all 50 directory listings on 2026-12-18 from an environment with working DNS. The repository exports record the reviewed listings and data gaps: `resources-export.csv` and `resources-export.json`.

## Status and follow-up

- 42 listings have `last_checked: 2026-12-18` and status `Muse live check reported 2026-12-18` in both exports.
- Eight listings need Muse/Beam follow-up: Arizona DES Nutrition Assistance (SNAP), Arizona DES Family Assistance, Contact Jordan, SoFi Invest, Stash, Klarna, Ibotta, and Acorns.
- The only referral-note cards are SoFi Invest, Stash, Klarna, Ibotta, and Acorns. Each says: “Referral link supplied; check current terms with the provider.” Acorns also needs Jordan's visual check because extracted landing text showed “invalid referral code” near the code field.
- Unknown audience, joiner benefit, and required steps remain blank in the exports. The proposed Beacons tab mappings are flagged for Muse/Beam confirmation.
- No reward amount has been added. Confirm current eligibility and terms with providers.
- [x] No offer amounts have been added to the directory.
- [ ] Review the directory's affirmative referral disclosure: “These are referral links. Jordan may receive compensation or another benefit when you use one.” Confirm this accurately describes every link and revise if Jordan's compensation arrangement differs.
- [x] Muse's live review reported the 50 listing destinations on 2026-12-18. The updated SRP and Maricopa County links are recorded in `resources.html`.
- [x] Muse's live review covered the 50 listing destinations, including Family Housing Hub, Arizona Legal Help, Be Connected, Veterans Crisis Line, veteran/family resources, Arizona/Phoenix services, and VA resources on 2026-12-18.
- Proposed Beacons tab mappings remain flagged for Muse/Beam confirmation in the exports; do not treat mappings as live-confirmed.
- [x] Muse-checked listings are dated 2026-12-18. Unchecked listing dates and unconfirmed export fields remain blank.
- [ ] Confirm public-service cards remain clearly identified as free public resources and separate from any compensated referral. Ensure disclosure appears adjacent to every tracked referral link and describes any material connection accurately.
- [ ] Have BEAM review Beacons offer/link wording. Recommended reciprocal Beacons button: **Explore Our Full Phoenix & Veteran Resource Hub**, linking to <https://jordancanreferu.github.io/>.
- [x] Add the supplied `parrot-logo.png` as the homepage hero image, favicon, and Open Graph/Twitter share image. The asset was present on `main`; the live deployment still needs visual confirmation.
- [x] Check desktop and 390px mobile layouts for horizontal overflow; both fit the viewport.
- [x] Check internal links/anchors, the directory redirect, search/category filtering, empty state, browser console, and `git diff --check`.
- [x] Confirm the Google verification file, sitemap, favicon, share image, and local logo asset remain present.
- External listing destinations were reported live-checked by Muse on 2026-12-18.
- Do not merge or publish without Jordan's approval.

## Applied resource link updates

- Maricopa County Human Services: `https://www.maricopa.gov/5883/Apply-for-Help`
- SRP assistance: `https://www.srpnet.com/customer-service/residential-electric/financial-assistance`
- PHX C.A.R.E.S.: `https://www.phoenix.gov/administration/departments/homeless-solutions/coordinated-homeless-response.html`
- Arizona Military Family Relief Fund: `https://dvs.az.gov/services/financial-assistance/military-family-relief-fund`
- LIHEAP: `https://des.az.gov/services/basic-needs/shelter-housing/utility-assistance/liheap-faqs`

PHX C.A.R.E.S. is described as the City's encampment reporting/outreach system, not a walk-in help desk. The page carries the requested one-line note: “Links last checked Dec 18, 2026; confirm eligibility and terms with each provider.”

## Repository checks

PR #2's existing fixes remain in place: the `directory.html` redirect, homepage anchors, widened disclosure, seal overlap adjustment, Beacons copy cleanup, and `check_links.py`. The Google Search Console verification file and `sitemap.xml` remain at the repository root.

Desktop/mobile layout, internal links and anchors, browser console, and `git diff --check` passed locally on the PR branch. Do not merge or publish without Jordan's approval.
