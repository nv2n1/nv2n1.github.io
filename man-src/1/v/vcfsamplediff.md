---
title: "vcfsamplediff(1)"
name: "vcfsamplediff"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfsamplediff/"
description: "vcfsamplediff"
---

<p><b>vcfsamplediff</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfsamplediff options [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Establish putative somatic variants using reported differences between germline and somatic samples. Tags each record where the listed sample genotypes differ with . The first sample is assumed to be germline, the second somatic. Each record is tagged with ={germline,somatic,loh} to specify the type of variant given the genotype difference between the two samples.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -s --strict     Require that no observations in the germline support the somatic alternate.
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
