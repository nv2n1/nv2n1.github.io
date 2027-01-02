---
title: "vcfld(1)"
name: "vcfld"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfld/"
description: "vcfld"
---

<p><b>vcfld</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfld –target 0,1,2,3,4,5,6,7 –background 11,12,13,16,17,19,22 –file my.vcf -e -d -r</code></pre><h2>DESCRIPTION</h2>
<p>Compute LD</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>required: t,target     -- argument: a zero base comma separated list of target individuals corresponding to VCF columns        
required: b,background -- argument: a zero base comma separated list of background individuals corresponding to VCF columns    
required: f,file       -- argument: a properly formatted phased VCF file                                                       
required: y,type       -- argument: type of genotype likelihood: PL, GL or GP                                                  
optional: w,window     -- argument: window size to average LD; default is 1000                                                 
optional: e,external   -- switch: population to calculate LD expectation; default is target                                    
optional: d,derived    -- switch: which haplotype to count &quot;00&quot; vs &quot;11&quot;; default &quot;00&quot;,                                   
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
