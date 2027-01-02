---
title: "plotHaps(1)"
name: "plothaps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plothaps/"
description: "plotHaps"
---

<p><b>plotHaps</b></p>  <h2>DESCRIPTION</h2>
<p><b>plotHaps</b> provides the formatted output that can be used with `bin/plotHaplotypes.R'.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Output : haplotype matrix and positions
**plotHaps**  --target 0,1,2,3,4,5,6,7  --file my.phased.vcf.gz                                                           
required: t,target     -- argument: a zero base comma separated list of target individuals corrisponding to VCF column s        
required: r,region     -- argument: a tabix compliant genomic range : &quot;seqid:start-end&quot; or &quot;seqid&quot;                          
required: f,file       -- argument: proper formatted phased VCF file                                                            
required: y,type       -- argument: genotype likelihood format: PL,GP,GP                                                        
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
