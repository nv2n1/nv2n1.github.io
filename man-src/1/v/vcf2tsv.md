---
title: "vcf2tsv(1)"
name: "vcf2tsv"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf2tsv/"
description: "vcf2tsv"
---

<p><b>vcf2tsv</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcf2tsv [-n null_string] [-g] [vcf file]</code></pre><h2>DESCRIPTION</h2>
<p>Converts VCF to per-allelle or per-genotype tab-delimited format, using null string to replace empty values in the table. Specifying -g will output one line per sample with genotype information. When there is more than one alt allele there will be multiple rows, one for each allele and, the info will match the `A' index</p> <h2>OPTIONS</h2>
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
