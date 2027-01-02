---
title: "vcf2dag(1)"
name: "vcf2dag"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf2dag/"
description: "vcf2dag"
---

<p><b>vcf2dag</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcf2dag options []</code></pre><h2>DESCRIPTION</h2>
<p>Modify VCF to be able to build a directed acyclic graph (DAG)</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -r, --reference FILE         FASTA reference file.
Modify the VCF file so that homozygous regions are included as REF/. calls.
For each ref and alt allele, assign an index.  These steps are sufficient to
enable use of the VCF as a DAG (specifically a partially-ordered graph).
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
