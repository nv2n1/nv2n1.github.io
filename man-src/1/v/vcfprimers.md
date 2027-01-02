---
title: "vcfprimers(1)"
name: "vcfprimers"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfprimers/"
description: "vcfprimers"
---

<p><b>vcfprimers</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfprimers options</code></pre><h2>DESCRIPTION</h2>
<p>For each VCF record, extract the flanking sequences, and write them to stdout as FASTA records suitable for alignment.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --fasta-reference  FASTA reference file to use to obtain primer sequences
    -l, --primer-length    The length of the primer sequences on each side of the variant
This tool is intended for use in designing validation
experiments.  Primers extracted which would flank all of the alleles at multi-allelic
sites.  The name of the FASTA &quot;reads&quot; indicates the VCF record which they apply to.
The form is &gt;CHROM_POS_LEFT for the 3' primer and &gt;CHROM_POS_RIGHT for the 5' primer,
for example:
&gt;20_233255_LEFT
CCATTGTATATATAGACCATAATTTCTTTATCCAATCATCTGTTGATGGA
&gt;20_233255_RIGHT
ACTCAGTTGATTCCATACCTTTGCCATCATGAATCATGTTGTAATAAACA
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
