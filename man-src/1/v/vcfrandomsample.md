---
title: "vcfrandomsample(1)"
name: "vcfrandomsample"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfrandomsample/"
description: "vcfrandomsample"
---

<p><b>vcfrandomsample</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfrandomsample options []</code></pre><h2>DESCRIPTION</h2>
<p>Randomly sample sites from an input VCF file, which may be provided as stdin. Scale the sampling probability by the field specified in KEY. This may be used to provide uniform sampling across allele frequencies, for instance.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -r, --rate RATE          base sampling probability per locus
    -s, --scale-by KEY       scale sampling likelihood by this Float info field
    -p, --random-seed N      use this random seed (by default read from /dev/random)
    -q, --pseudorandom-seed  use a pseudorandom seed (by default read from /dev/random)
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
