---
title: "vcfcombine(1)"
name: "vcfcombine"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfcombine/"
description: "vcfcombine"
---

<p><b>vcfcombine</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfcombine [vcf file] [vcf file] ...</code></pre><h2>DESCRIPTION</h2>
<p>Combine VCF files positionally, combining samples when sites and alleles are identical. Any number of VCF files may be combined. The INFO field and other columns are taken from one of the files which are combined when records in multiple files match. Alleles must have identical ordering to be combined into one record. If they do not, multiple records will be emitted.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -h --help           This text.
    -v --version        Print version.
    -r --region REGION  A region specifier of the form chrN:x-y to bound the merge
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
