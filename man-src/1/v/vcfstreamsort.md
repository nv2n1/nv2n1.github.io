---
title: "vcfstreamsort(1)"
name: "vcfstreamsort"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfstreamsort/"
description: "vcfstreamsort"
---

<p><b>vcfstreamsort</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfstreamsort options [vcf file]</code></pre><h2>DESCRIPTION</h2>
<p>Sorts the input (either stdin or file) using a streaming sort algorithm. Guarantees that the positional order is correct provided out-of-order variants are no more than 100 positions in the VCF file apart.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -h, --help             this dialog
    -w, --window N         number of sites to sort (default 10000)
    -a, --all              load all sites and then sort in memory
Type: transformation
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
