---
title: "vcfremoveaberrantgenotypes(1)"
name: "vcfremoveaberrantgenotypes"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfremoveaberrantgenotypes/"
description: "vcfremoveaberrantgenotypes"
---

<p><b>vcfremoveaberrantgenotypes</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfremoveaberrantgenotypes</code></pre><h2>DESCRIPTION</h2>
<p>strips samples which are homozygous but have observations implying heterozygosity. Remove samples for which the reported genotype (GT) and observation counts disagree (AO, RO).</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Type: transformation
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
