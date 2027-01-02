---
title: "hapLrt(1)"
name: "haplrt"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haplrt/"
description: "hapLrt"
---

<p><b>hapLrt</b></p> <h2>SYNOPSIS</h2>
<pre><code>hapLRT –target 0,1,2,3,4,5,6,7 –background 11,12,13,16,17,19,22 –type GP –file my.vcf</code></pre><h2>DESCRIPTION</h2>
<p>HapLRT is a likelihood ratio test for haplotype lengths. The lengths are modeled with an exponential distribution. The sign denotes if the target has longer haplotypes (1) or the background (-1).</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Output : 4 columns :                             
     1. seqid                                    
     2. position                                 
     3. mean target haplotype length             
     4. mean background haplotype length         
     5. p-value from LRT                         
     6. sign                                     
required: t,target     -- argument: a zero base comma separated list of target individuals corresponding to VCF columns        
required: b,background -- argument: a zero base comma separated list of background individuals corresponding to VCF columns    
required: f,file       -- argument: a properly formatted phased VCF file                                                       
required: y,type       -- argument: type of genotype likelihood: PL, GL, GT or GP                                                  
optional: r,region     -- argument: a genomic range to calculate **hapLrt** on in the format : &quot;seqid:start-end&quot; or &quot;seqid&quot; 
Type: genotype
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
