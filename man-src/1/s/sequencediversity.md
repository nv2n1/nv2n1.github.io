---
title: "sequenceDiversity(1)"
name: "sequencediversity"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sequencediversity/"
description: "sequenceDiversity"
---

<p><b>sequenceDiversity</b></p> <h2>SYNOPSIS</h2>
<pre><code>sequenceDiversity –target 0,1,2,3,4,5,6,7 –file my.vcf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sequenceDiversity</b> program calculates two popular metrics of haplotype diversity: pi and extended haplotype homozygoisty (eHH). Pi is calculated using the Nei and Li 1979 formulation. eHH a convenient way to think about haplotype diversity. When eHH = 0 all haplotypes in the window are unique and when eHH = 1 all haplotypes in the window are identical.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Output : 5 columns:
         1.  seqid
         2.  start of window
         3.  end of window  
         4.  pi             
         5.  eHH            
required: t,target     -- argument: a zero base comma separated list of target individuals corresponding to VCF columns        
required: f,file       -- argument: a properly formatted phased VCF file                                                       
required: y,type       -- argument: type of genotype likelihood: PL, GL or GP                                                  
optional: a,af         -- sites less than af  are filtered out; default is 0                                          
optional: r,region     -- argument: a tabix compliant region : &quot;seqid:0-100&quot; or &quot;seqid&quot;                                    
optional: w,window     -- argument: the number of SNPs per window; default is 20                                               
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
