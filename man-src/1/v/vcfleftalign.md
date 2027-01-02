---
title: "vcfleftalign(1)"
name: "vcfleftalign"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfleftalign/"
description: "vcfleftalign"
---

<p><b>vcfleftalign</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfleftalign options [file]</code></pre><h2>DESCRIPTION</h2>
<p>Left-align indels and complex variants in the input using a pairwise ref/alt alignment followed by a heuristic, iterative left realignment process that shifts indel representations to their absolute leftmost (5’) extent.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>This is the same procedure used in the internal left alignment in
freebayes, and can be used when preparing VCF files for input to
freebayes to decrease positional representation differences between
the input alleles and left-realigned alignments.
options:
        -r, --reference FILE  Use this reference as a basis for realignment.
        -w, --window N        Use a window of this many bp when left aligning (150).
Left-aligns variants in the specified input file or stdin.  Window
size is determined dynamically according to the entropy of the regions
flanking the indel.  These must have entropy &gt; 1 bit/bp, or be shorter
than ~5kb.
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
