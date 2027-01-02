---
title: "permuteGPAT++(1)"
name: "permutegpat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-permutegpat/"
description: "permuteGPAT++"
---

<p><b>permuteGPAT++</b></p> <h2>SYNOPSIS</h2>
<pre><code>permuteGPAT++ -f gpat.txt -n 5 -s 1</code></pre><h2>DESCRIPTION</h2>
<p><b>permuteGPAT++</b> is a method for adding empirical p-values to a GPAT++ score.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>     Currently **permuteGPAT++** only supports wcFst, but will be extended.    
OUTPUT: **permuteGPAT++** will append three additional columns:
        1. The number of successes                         
        2. The number of trials                            
        3. The empirical p-value                           
file:    f   -- argument: the input file     
number:  n   -- argument: the number of permutations to run for each value [1000]
success: s   -- argument: stop permutations after 's' successes [1]
Type: phenotype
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
