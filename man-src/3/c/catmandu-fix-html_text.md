---
title: "Catmandu::Fix::html_text(3)"
name: "catmandu-fix-html_text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-html_text/"
description: "Catmandu::Fix::html_text – keep only the textual data in the HTML"
---

<p>Catmandu::Fix::html_text – keep only the textual data in the HTML</p> <h2>SYNOPSIS</h2>
<pre><code>   # keep only the text
   html_text()
   # returns:
   #  html: "&lt;html&gt;...&lt;/html&gt;"
   # keep only the text but return an array_ref
   html_text(split:1)
   # returns:
   #  html:
   #    - &lt;html&gt;
   #    - ...
   #    - &lt;/html&gt;</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
