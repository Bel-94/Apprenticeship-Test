# Question 2 — Optimize a Slow-Loading Page

Explain at least 3 causes and their fixes.

---

## 1. Large, Unoptimized Images

**Cause:**  
High-resolution images delivered as-is.

**Fix:**  
- Compress images (WebP/AVIF).  
- Serve responsive images using `srcset`.  
- Lazy-load below-the-fold images with `loading="lazy"`.  
- Use a CDN.

---

## 2. Blocking Render or Large JavaScript Bundles

**Cause:**  
Non-critical JS loaded synchronously or big bundles that block parsing.

**Fix:**  
- Split bundles (code-splitting).  
- Load non-critical scripts with `defer` or `async`.  
- Tree-shake unused code.  
- Use server-side rendering (SSR) or prerender critical content.

---

## 3. Too Many HTTP Requests / No Caching

**Cause:**  
Many small assets and missing cache headers.

**Fix:**  
- Combine/minify CSS & JS where sensible.  
- Enable long-term caching with cache-busting filenames (e.g., content hashes).  
- Use HTTP/2 or HTTP/3.  
- Use a CDN.

---

## 4. Slow Backend / Unoptimized API

**Cause:**  
Slow database queries or synchronous blocking operations.

**Fix:**  
- Add caching (CDN, Redis).  
- Optimize database queries and indexes.  
- Paginate large responses.  
- Use async processing for long tasks.

---

## 5. Large CSS & Unused CSS

**Cause:**  
Shipping full framework CSS without using most of it.

**Fix:**  
- Purge unused CSS (e.g., PurgeCSS).  
- Inline critical CSS for first paint.

---

## 6. Poor Resource Priority

**Cause:**  
Fonts, ads, or analytics blocking first paint.

**Fix:**  
- Preload critical fonts.  
- Defer analytics.  
- Set proper resource hints (`preload`, `prefetch`).

---

## Metrics to Measure Improvement

- Largest Contentful Paint (LCP)  
- First Contentful Paint (FCP)  
- Time to Interactive (TTI)  
- Tools: Lighthouse, WebPageTest
