---
title: "Catmandu::Fix::uri_encode(3)"
name: "catmandu-fix-uri_encode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-uri_encode/"
description: "Catmandu::Fix::uri_encode – percent encode a URI"
---

<p>Catmandu::Fix::uri_encode – percent encode a URI</p> <h2>SYNOPSIS</h2>
<pre><code>    # 'café' =&gt; '3%A9'
    uri_encode(place)
    # 'ὁ τῶν Πέρσων βασιλεύς' =&gt; '%E1%BD%81+%CF%84%E1%BF%B6%CE%BD+%CE%A0%CE%AD%CF%81%CF%83%CF%89%CE%BD+%CE%B2%CE%B1%CF%83%CE%B9%CE%BB%CE%B5%CF%8D%CF%82'
    uri_encode(title)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix, Catmandu::Fix::uri_decode, URI::Escape</p>
