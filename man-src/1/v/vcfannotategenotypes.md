---
title: "vcfannotategenotypes(1)"
name: "vcfannotategenotypes"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfannotategenotypes/"
description: "vcfannotategenotypes"
---

<p><b>vcfannotategenotypes</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfannotategenotypes</code></pre><h2>DESCRIPTION</h2>
<p>Examine genotype correspondence. Annotate genotypes in the first file with genotypes in the second adding the genotype as another flag to each sample filed in the first file. annotation-tag is the name of the sample flag which is added to store the annotation. also adds a `has_variant' flag for sites where the second file has a variant.</p> <h2>OPTIONS</h2>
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
