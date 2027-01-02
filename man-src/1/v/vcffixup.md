---
title: "vcffixup(1)"
name: "vcffixup"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcffixup/"
description: "vcffixup"
---

<p><b>vcffixup</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcffixup</code></pre><h2>DESCRIPTION</h2>
<p>Generates a VCF stream where AC and NS have been generated for each record using sample genotypes</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Count the allele frequencies across alleles present in each record in the VCF file. (Similar to vcftools --freq.)
Uses genotypes from the VCF file to correct AC (alternate allele count), AF
(alternate allele frequency), NS (number of called), in the VCF records.  For
example:
    % vcfkeepsamples file.vcf NA12878 | **vcffixup** - | vcffilter -f &quot;AC &gt; 0&quot;
Would downsample file.vcf to only NA12878, removing sites for which the sample
was not called as polymorphic.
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
