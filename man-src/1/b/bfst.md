---
title: "bFst(1)"
name: "bfst"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bfst/"
description: "bFst"
---

<p><b>bFst</b></p> <h2>SYNOPSIS</h2>
<pre><code>bFst –target 0,1,2,3,4,5,6,7 –background 11,12,13,16,17,19,22 –file my.vcf –deltaaf 0.1</code></pre><h2>DESCRIPTION</h2>
<p><b>bFst</b> is a Bayesian approach to Fst. Importantly <b>bFst</b> accounts for genotype uncertainty in the model using genotype likelihoods. For a more detailed description see: `A Bayesian approach to inferring population structure from dominant markers’ by Holsinger et al. Molecular Ecology Vol 11, issue 7 2002. The likelihood function has been modified to use genotype likelihoods provided by variant callers. There are five free parameters estimated in the model: each subpopulation’s allele frequency and Fis (fixation index, within each subpopulation), a free parameter for the total population’s allele frequency, and Fst.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Output : 11 columns :                          
     1.  Seqid                                     
     2.  Position                    
     3.  Observed allele frequency in target.        
     4.  Estimated allele frequency in target.     
     5.  Observed allele frequency in background.  
     6.  Estimated allele frequency in background. 
     7.  Observed allele frequency combined.         
     8.  Estimated allele frequency in combined.   
     9.  ML estimate of Fst (mean)           
     10. Lower bound of the 95% credible interval  
     11. Upper bound of the 95% credible interval  
required: t,target     -- a zero bases comma separated list of target individuals corrisponding to VCF columns
required: b,background -- a zero bases comma separated list of background individuals corrisponding to VCF columns
required: f,file a     -- a proper formatted VCF file.  the FORMAT field MUST contain &quot;PL&quot;
required: d,deltaaf    -- skip sites were the difference in allele frequency is less than deltaaf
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
