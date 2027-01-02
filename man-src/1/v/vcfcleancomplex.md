---
title: "vcfcleancomplex(1)"
name: "vcfcleancomplex"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfcleancomplex/"
description: "vcfcleancomplex"
---

<p><b>vcfcleancomplex</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfcleancomplex</code></pre><h2>DESCRIPTION</h2>
<p>Removes reference-matching sequence from complex alleles and adjusts records to reflect positional change.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Generate a VCF stream in which 'long' non-complexalleles have their position corrected.
assumes that VCF records can't overlap 5'-&gt;3'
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
