---
title: "permuteSmooth(1)"
name: "permutesmooth"
section: "1"
letter: "p"
url: "/docs/linux/man/1-permutesmooth/"
description: "permuteSmooth"
---

<p><b>permuteSmooth</b></p> <h2>SYNOPSIS</h2>
<pre><code>permuteSmooth -s wcFst.smooth.txt -f wcFst.txt -n 5 -s 1</code></pre><h2>DESCRIPTION</h2>
<p><b>permuteSmooth</b> is a method for adding empirical p-values smoothed wcFst scores.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Required:
      file:     f   -- argument: original wcFst data     
      smoothed: s   -- argument: smoothed wcFst data     
      format:   y   -- argument: [swcFst, segwcFst]      
Optional:
      number:   n   -- argument: the number of permutations to run for each value [1000]
      success:  u   -- argument: stop permutations after 's' successes [1]
      success:  x   -- argument: number of threads [1]
OUTPUT: **permuteSmooth** will append three additional columns:
        1. The number of successes                            
        2. The number of trials                               
        3. The empirical p-value                              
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
