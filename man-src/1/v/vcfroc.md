---
title: "vcfroc(1)"
name: "vcfroc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfroc/"
description: "vcfroc"
---

<p><b>vcfroc</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfroc options []</code></pre><h2>DESCRIPTION</h2>
<p>Generates a pseudo-ROC curve using sensitivity and specificity estimated against a putative truth set. Thresholding is provided by successive QUAL cutoffs.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -t, --truth-vcf FILE      use this VCF as ground truth for ROC generation
    -w, --window-size N       compare records up to this many bp away (default 30)
    -c, --complex             directly compare complex alleles, don't parse into primitives
    -r, --reference FILE      FASTA reference file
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
