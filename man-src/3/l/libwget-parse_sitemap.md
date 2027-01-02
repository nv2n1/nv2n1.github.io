---
title: "libwget-parse_sitemap(3)"
name: "libwget-parse_sitemap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-parse_sitemap/"
description: "libwget-parse_sitemap – Sitemap URL extraction routines"
---

<p>libwget-parse_sitemap – Sitemap URL extraction routines</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct sitemap_context</p><h3>Functions</h3><pre><code>void wget_sitemap_get_urls_inline (const char *sitemap, wget_vector **urls, wget_vector **sitemap_urls)</code></pre><h2>Detailed Description</h2>
<p>Routines for URL extraction from Sitemap XML data.</p> <h2>Function Documentation</h2> <h3>void wget_sitemap_get_urls_inline (const char * sitemap, wget_vector ** urls, wget_vector ** sitemap_urls)</h3>
<p><b>Parameters</b></p>
<p><i>sitemap</i> Sitemap XML data
<br/>
<i>urls</i> Pointer to return vector of URLs
<br/>
<i>sitemap_urls</i> Pointer to return vector of sitemap URLs</p>
<p>Finds all URLs and sitemap URLs within the Sitemap XML data sitemap and returns them as vector in urls and/or sitemap_urls.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
