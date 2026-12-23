# Karanjit & Navneet – Wedding Invitation

The website is split in two:

| File | What it holds | Who edits it |
|---|---|---|
| `content.json` | **All text**: names, dates, programme, venue, phone numbers, Punjabi & English wording | Anyone, using the editor page |
| `index.html` | Design only (colours, curtains, animations) | Developer only |
| `admin.html` | The editor page | – |

## Editing the content (no coding needed)

Open **`https://<your-site>/admin.html`** (for example `https://hardeep-singh.github.io/karan-wedding-invitation/admin.html`).

1. Open a section (e.g. *Programme*), change the text.
   - Lists (events, phone numbers, people) have **+ Add**, **↑ ↓** and **Remove** buttons.
   - In long text boxes, press Enter for a new line.
2. Click **Preview** to see the page with your changes (nothing is published yet).
3. Click **Publish changes**. The live site updates in about 1–2 minutes.

### One-time setup for publishing (each editor does this once)

Publishing needs a GitHub token that can change only this repository:

1. The editor needs a GitHub account and must be added to the repo (see below).
2. Go to GitHub → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
3. Repository access: **Only select repositories** → `karan-wedding-invitation`.
4. Permissions → Repository permissions → **Contents: Read and write**. Leave everything else as is.
5. Copy the token, open `admin.html` → **Publishing settings**, paste it, click **Save settings**.

The token is stored only in that person's browser. Click **Forget token** on a shared computer.

**No token?** Use **Download file**, then on GitHub open the repo → **Add file → Upload files** → upload `content.json` → **Commit changes**.

## Adding photos to the Gallery

1. On GitHub open the repo → `images` → `gallery`.
2. Click **Add file → Upload files** and drag in your photos (you can drag a whole folder or many photos at once). JPG, PNG, WEBP and iPhone HEIC all work.
3. Click **Commit changes**.

That's it. A GitHub Action (**Actions** tab → *Update photo gallery*) then makes phone-friendly copies, fixes rotation and updates the list; about 2–3 minutes later the photos appear in the **Gallery** section of the website. The Gallery section stays hidden while the folder is empty.

- Photos are shown in **file-name order**: name them `01-…`, `02-…` to choose the order.
- To remove a photo, delete it from `images/gallery/` (not from `web/` or `thumbs/`).
- Don't edit `images/gallery/web/`, `thumbs/` or `gallery.json` by hand: they are rebuilt automatically.
- On a phone, open github.com in the browser (not the GitHub app) and choose "Desktop site" to see the Upload button.

## Giving control to another person

1. On GitHub open the repo → **Settings → Collaborators → Add people** → enter their GitHub username or email.
2. They accept the invitation e-mail, then follow the one-time setup above.
3. To take access away: remove them from **Collaborators**. Their token stops working immediately.

Every change is saved in the repo history (**Commits** tab), so any mistake can be undone by reverting that commit.

## Notes for the developer

- New fields added to `content.json` appear in the editor automatically. Add a friendly label in the `LABELS` list in `admin.html` if you want one, and use the field in `index.html` with `data-c="section.field"`.
- `event.start` / `event.end` use the format `YYYY-MM-DDTHH:MM` in the time zone given by `event.timezoneOffset` (India: `+05:30`). They drive the countdown and the "Add to calendar" link.
- Phone `number` must include the country code (e.g. `+919463133122`).
- Open the site through a web server (GitHub Pages, or `python3 -m http.server`), not by double-clicking `index.html`: the browser blocks loading `content.json` from a local file.
