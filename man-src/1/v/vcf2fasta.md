---
title: "vcf2fasta(1)"
name: "vcf2fasta"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf2fasta/"
description: "vcf2fasta"
---

<p><b>vcf2fasta</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcf2fasta options [file]</code></pre><h2>DESCRIPTION</h2>
<p>Generates sample_seq:N.fa for each sample, reference sequence, and chromosomal copy N in [0,1... ploidy]. Each sequence in the fasta file is named using the same pattern used for the file name, allowing them to be combined.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --reference REF     Use this reference when decomposing samples.
    -p, --prefix PREFIX     Affix this output prefix to each file, none by default
    -P, --default-ploidy N  Set a default ploidy for samples which do not have
                            information in the first record (2).
    -n VAL                  Set string value to output for missing calls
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
