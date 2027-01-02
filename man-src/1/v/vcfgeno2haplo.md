---
title: "vcfgeno2haplo(1)"
name: "vcfgeno2haplo"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfgeno2haplo/"
description: "vcfgeno2haplo"
---

<p><b>vcfgeno2haplo</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfgeno2haplo options []</code></pre><h2>DESCRIPTION</h2>
<p>Convert genotype-based phased alleles within –window-size into haplotype alleles. Will break haplotype construction when encountering non-phased genotypes on input.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -h, --help              Print this message
    -v, --version           Print version
    -r, --reference FILE    FASTA reference file
    -w, --window-size N     Merge variants at most this many bp apart (default 30)
    -o, --only-variants     Don't output the entire haplotype, just concatenate
                            REF/ALT strings (delimited by &quot;:&quot;)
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
