---
title: "genotypeSummary(1)"
name: "genotypesummary"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genotypesummary/"
description: "genotypeSummary"
---

<p><b>genotypeSummary</b></p> <h2>SYNOPSIS</h2>
<pre><code>genotypeSummmary –type PL –target 0,1,2,3,4,5,6,7 –file my.vcf –snp</code></pre><h2>DESCRIPTION</h2>
<p>Generates a table of genotype counts. Summarizes genotype counts for bi-allelic SNVs and indel</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>output: table of genotype counts for each individual.
required: t,target     -- a zero based comma separated list of target individuals corresponding to VCF columns        
required: f,file       -- proper formatted VCF                                                                        
required, y,type       -- genotype likelihood format; genotype : GL,PL,GP                                             
optional, r,region     -- a tabix compliant region : chr1:1-1000 or chr1                                              
optional, s,snp        -- Only count SNPs                                              
optional, a,ancestral  -- describe counts relative to the ancestral allele defined as AA in INFO
Type: statistics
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
