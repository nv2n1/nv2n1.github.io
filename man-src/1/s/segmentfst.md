---
title: "segmentFst(1)"
name: "segmentfst"
section: "1"
letter: "s"
url: "/docs/linux/man/1-segmentfst/"
description: "segmentFst"
---

<p><b>segmentFst</b></p> <h2>SYNOPSIS</h2>
<pre><code>segmentFst -s 0.7 -f wcFst.output.txt</code></pre><h2>DESCRIPTION</h2>
<p><b>segmentFst</b> creates genomic segments (bed file) for regions with high wcFst</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>**segmentFst** provides a way to find continious regions with high Fst values.  It takes the output of wcFst and produces a BED file.  These high Fst region can be permutated with 'permuteGPATwindow'
Output : 8 columns :                 
     1. Seqid                        
     2. Start (zero based)           
     3. End   (zero based)           
     4. Average Fst                  
     5. Average high Fst (Fst &gt; -s)  
     6. N Fst values in segment      
     7. N high fst values in segment 
     8. Segment length               
required: -f            -- Output from wcFst     
optional: -s            -- High Fst cutoff [0.8] 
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
