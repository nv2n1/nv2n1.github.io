---
title: "Catmandu::Fix::html_filter_tag(3)"
name: "catmandu-fix-html_filter_tag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-html_filter_tag/"
description: "Catmandu::Fix::html_filter_tag – filter html tags"
---

<p>Catmandu::Fix::html_filter_tag – filter html tags</p> <h2>SYNOPSIS</h2>
<pre><code>   # keep only the meta tags information
   html_filter_tag(meta)
   # produces:
   # ---
   # html:
   #   - [S,html,{},[],&lt;html&gt;]
   #   - ...
   #   - [E,html,&lt;/html&gt;]
   # group all attributes of the meta tags grouped by name
   html_filter_tag(meta,group_by:name)
   # produces:
   # ---
   # html:
   #  citation_author:
   #   content: Linda M. Scott
   #  citation_doi:
   #   content: 10.1353/asr.0.0023
   #  citation_fulltext_html_url:
   #   content: https://muse.jhu.edu/article/260988
   #  citation_issn:
   #   content: 1534-7311
   # {etc}</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
