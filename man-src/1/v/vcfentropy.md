---
title: "vcfentropy(1)"
name: "vcfentropy"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfentropy/"
description: "vcfentropy"
---

<p><b>vcfentropy</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfentropy options</code></pre><h2>DESCRIPTION</h2>
<p>Annotate VCF records with the Shannon entropy of flanking sequence. Anotates the output VCF file with, for each record, EntropyLeft, EntropyRight, EntropyCenter, which are the entropies of the sequence of the given window size to the left, right, and center of the record. Also adds EntropyRef and EntropyAlt for each alt.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --fasta-reference  FASTA reference file to use to obtain flanking sequences
    -w, --window-size      Size of the window over which to calculate entropy
Type: metrics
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
