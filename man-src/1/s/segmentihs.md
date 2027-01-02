---
title: "segmentIhs(1)"
name: "segmentihs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-segmentihs/"
description: "segmentIhs"
---

<p><b>segmentIhs</b></p> <h2>SYNOPSIS</h2>
<pre><code>segmentFst -s 2 -f iHS.normalized.output.txt</code></pre><h2>DESCRIPTION</h2>
<p>Creates genomic segments (bed file) for regions with high wcFst</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Output : 8 columns :                 
     1. Seqid                        
     2. Start (zero based)           
     3. End   (zero based)           
     4. Average iHS                  
     5. Average high Fst (iHS &gt; -s)  
     6. N iHS values in segment      
     7. N high iHS values in segment 
     8. Segment length               
required: -f            -- Output from normalizeIHS     
optional: -s            -- High absolute iHS cutoff [2] 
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
