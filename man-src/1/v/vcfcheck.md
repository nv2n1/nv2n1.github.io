---
title: "vcfcheck(1)"
name: "vcfcheck"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfcheck/"
description: "vcfcheck"
---

<p><b>vcfcheck</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfcheck options</code></pre><h2>DESCRIPTION</h2>
<p>Validate integrity and identity of the VCF by verifying that the VCF record’s REF matches a given reference file.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --fasta-reference  FASTA reference file to use to obtain primer sequences.
    -x, --exclude-failures If a record fails, don't print it.  Otherwise do.
    -k, --keep-failures    Print if the record fails, otherwise not.
    -i, --ignore-case      Ignore case differences between FASTA reference and vcf.
    -h, --help             Print this message.
    -v, --version          Print version.
Type: metrics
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
