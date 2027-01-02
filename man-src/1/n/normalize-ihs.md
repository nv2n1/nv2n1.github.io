---
title: "normalize-iHS(1)"
name: "normalize-ihs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-normalize-ihs/"
description: "normalize-iHS"
---

<p><b>normalize-iHS</b></p> <h2>SYNOPSIS</h2>
<pre><code>normalizeHS -s 0.01 -f input.txt</code></pre><h2>DESCRIPTION</h2>
<p>normalizes iHS or XP-EHH scores.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>A cross-population extended haplotype homozygosity (XP-EHH) score is
directional: a positive score suggests selection is likely to have
happened in population A, whereas a negative score suggests the same
about population B. See for example
https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2687721/
Output : **normalize-iHS** adds one additional column to input (normalized score).
required: -f            -- Output from iHS or XPEHH 
optional: -s            -- Max AF diff for window [0.01]
Type: genotype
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
