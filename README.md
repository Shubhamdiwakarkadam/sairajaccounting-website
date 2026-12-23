# sairajaccounting.com

Static website for **Sairaj Accounting Solutions Pvt. Ltd.** (Badlapur (E) & Neral (W)).
Plain HTML, CSS and JavaScript, so it runs on GitHub Pages without a build step.

## Pages (27)

| Section | Files |
| --- | --- |
| Home | `index.html` |
| Services | `services/index.html` and 6 service pages: `income-tax`, `gst`, `accounting-audit`, `project-finance`, `rera`, `business-registration` |
| Industries | `industries/index.html` and 6 pages: `real-estate`, `traders-distributors`, `manufacturing-msme`, `professionals-salaried`, `startups`, `retail-shops` |
| About | `about.html` (Why Sairaj), `associates.html`, `careers.html` |
| Resources | `blog/index.html` and 4 articles, `compliance-calendar.html`, `faq.html` |
| Contact | `contact.html` (both offices with maps) |
| Other | `404.html`, `sitemap.xml`, `robots.txt`, `CNAME` |

## Editing

All the wording is in **`tools/content.py`** (services, FAQs, offices, blog posts, due dates).
After editing it, regenerate the pages:

```
python tools/build.py
```

- Colours and fonts: top of `assets/css/style.css` (`:root`).
- Enquiry forms open **WhatsApp** or the **email app** with the message filled in. The number and email are at the top of `assets/js/main.js`.
- Logo: `assets/img/logo.png` (header), `assets/img/logo-white.png` (footer) and `assets/img/logo-mark.png` (browser icon). Replace them keeping the same names.
- The compliance calendar shows the usual statutory due dates. Check them when the government extends a date.

## Preview locally

```
python -m http.server 8000
```
Then open http://localhost:8000. You can also double-click `index.html`.

## Publish on GitHub Pages

1. Create an empty repository on GitHub (for example `sairaj-website`).
2. In this folder:
   ```
   git init
   git add .
   git commit -m "Sairaj Accounting website"
   git branch -M main
   git remote add origin https://github.com/<your-username>/sairaj-website.git
   git push -u origin main
   ```
3. On GitHub, go to **Settings → Pages**. Under **Source**, choose **Deploy from a branch**. Select branch `main` and folder `/ (root)`, then click **Save**.
4. **Custom domain:** the `CNAME` file already contains `sairajaccounting.com`. At your domain registrar, add these DNS records:
   - `A` records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` record for `www`: `<your-username>.github.io`
   
   Back in **Settings → Pages**, tick **Enforce HTTPS** once the certificate is issued.

If you publish without the custom domain (at `username.github.io/sairaj-website/`), delete the `CNAME` file. All pages use relative links and work either way. The 404 page only works on the custom domain.
