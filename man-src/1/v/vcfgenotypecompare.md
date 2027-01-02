---
title: "vcfgenotypecompare(1)"
name: "vcfgenotypecompare"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfgenotypecompare/"
description: "vcfgenotypecompare"
---

<p><b>vcfgenotypecompare</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfgenotypecompare</code></pre><h2>DESCRIPTION</h2>
<p>adds statistics to the INFO field of the vcf file describing the amount of discrepancy between the genotypes (GT) in the vcf file and the genotypes reported in the . use this after vcfannotategenotypes to get correspondence statistics for two vcfs.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Type: statistics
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
