---
title: "vcfinfo2qual(1)"
name: "vcfinfo2qual"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfinfo2qual/"
description: "vcfinfo2qual"
---

<p><b>vcfinfo2qual</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfinfo2qual [key] [vcf_file]</code></pre><h2>DESCRIPTION</h2>
<p>Sets QUAL from info field tag keyed by [key]. The VCF file may be omitted and read from stdin. The average of the field is used if it contains multiple values.</p> <h2>OPTIONS</h2>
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
