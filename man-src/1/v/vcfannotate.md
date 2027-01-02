---
title: "vcfannotate(1)"
name: "vcfannotate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfannotate/"
description: "vcfannotate"
---

<p><b>vcfannotate</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfannotate options []</code></pre><h2>DESCRIPTION</h2>
<p>Intersect the records in the VCF file with targets provided in a BED file. Intersections are done on the reference sequences in the VCF file. If no VCF filename is specified on the command line (last argument) the VCF read from stdin.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -b, --bed   use annotations provided by this BED file
    -k, --key   use this INFO field key for the annotations
    -d, --default  use this INFO field key for records without annotations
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
