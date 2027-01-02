---
title: "fill-aa(1)"
name: "fill-aa"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fill-aa/"
description: "fill-aa – fill in ancestral alleles"
---

<p>fill-aa – fill in ancestral alleles</p> <h2>SYNOPSIS</h2>
<pre><code>fill-aa [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>zcat file.vcf.gz | fill-aa -a ancestral-alleles.fa.gz | bgzip -c &gt; out.vcf.gz</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> &lt;file.gz&gt;</dt> 
<dd>file containing acestral alleles</dd>
</dl>
