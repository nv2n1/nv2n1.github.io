---
title: "vcfdistance(1)"
name: "vcfdistance"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfdistance/"
description: "vcfdistance"
---

<p><b>vcfdistance</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfdistance [customtagname] &lt; [vcf file]</code></pre><h2>DESCRIPTION</h2>
<p>Adds a tag to each variant record which indicates the distance to the nearest variant. (defaults to BasesToClosestVariant if no custom tag name is given.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Type: metrics
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
