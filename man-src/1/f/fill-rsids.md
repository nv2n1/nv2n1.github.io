---
title: "fill-rsIDs(1)"
name: "fill-rsids"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fill-rsids/"
description: "fill-rsIDs – fill missing rsIDs"
---

<p>fill-rsIDs – fill missing rsIDs</p> <h2>SYNOPSIS</h2>
<pre><code>fill-rsIDs [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>zcat file.vcf.gz | fill-rsIDs -r dbSNP_ids_129.txt.bgz | bgzip -c &gt; out.vcf.gz</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b> &lt;file.bgz&gt;</dt> 
<dd>file containing ids</dd>
</dl>
