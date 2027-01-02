---
title: "Catmandu::HTML(3)"
name: "catmandu-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-html/"
description: "Catmandu::HTML – Modules for handling HTML data within the Catmandu framework"
---

<p>Catmandu::HTML – Modules for handling HTML data within the Catmandu framework</p> <h2>SYNOPSIS</h2>
<p>Command line client "catmandu":</p><pre><code>  catmandu convert HTML to JSON &lt; ex/test.html &gt; data/test.json
  catmandu convert JSON to HTML &lt; data/test.json &gt; ex/test.html
  # Keep the text
  curl -s http://librecat.org |
    catmandu convert HTML to Text --fix "html_text()"
  # Filter out the anchors
  curl -s http://librecat.org |
    catmandu convert HTML to Text --fix "html_filter_tag(a); html_text(join:\"\n\")"
  # Filter out the meta tags as YAML
  curl -s http://librecat.org |
    catmandu convert HTML to YAML --fix "html_filter_tag(meta, group_by:name)"</code></pre><p>See documentation of modules for more examples.</p><h2>AVAILABLE MODULES</h2>
<dl> 
<dt>Catmandu::Exporter::HTML</dt> 
<dd>Serialize HTML data</dd> 
<dt>Catmandu::Importer::HTML</dt> 
<dd>Parse HTML data</dd> 
<dt>Catmandu::Fix::html_filter_tag</dt> 
<dd>Filter HTML by name and optional group them</dd> 
<dt>Catmandu::Fix::html_filter_type</dt> 
<dd>Filter HTML by type</dd> 
<dt>Catmandu::Fix::html_text</dt> 
<dd>Select only the literal text values from the HTML</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is based on Catmandu</p> <h2>AUTHORS</h2>
<dl> 
<dt>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>The Perl software is copyright (c) 2018 by Patrick Hochstenbach. This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
