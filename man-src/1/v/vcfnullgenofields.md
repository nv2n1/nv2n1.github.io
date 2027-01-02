---
title: "vcfnullgenofields(1)"
name: "vcfnullgenofields"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfnullgenofields/"
description: "vcfnullgenofields"
---

<p><b>vcfnullgenofields</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfnullgenofields options</code></pre><h2>DESCRIPTION</h2>
<p>Makes the FORMAT for each variant line the same (uses all the FORMAT fields described in the header). Fills out per-sample fields to match FORMAT. Expands GT values of `.' with number of alleles based on ploidy (eg: `./.' for dipolid).</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -p, --ploidy N   the polidy of missing/null GT fields (default=2)
    -L, --expand_GL  fill in missing GL fields with 0 values (eg: 0,0,0 for diploid 2 alleles)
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
