---
title: "kalignfmt(1)"
name: "kalignfmt"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kalignfmt/"
description: "kalignfmt – Global and progressive multiple sequence alignment"
---

<p>kalignfmt – Global and progressive multiple sequence alignment</p> <h2>SYNOPSIS</h2>
<pre><code>kalignfmt-avx2 -i &lt;seq file&gt; -o &lt;out aln&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Kalign (3.3.4)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b></dt> 
<dd>: Output format. [Fasta]</dd> 
<dt><b>--reformat</b></dt> 
<dd>: Reformat existing alignment. [NA]</dd> 
<dt><b>--changename</b></dt> 
<dd>: Change sequence names to 1 .. N. [NA]</dd> 
<dt><b>--unalign</b></dt> 
<dd>: Remove gaps and write to fasta. [NA]</dd> 
<dt><b>--clean</b></dt> 
<dd>: Perform additional checks on alignment. [NA]</dd> 
<dt><b>--version</b> (<b>-V</b>/-v)</dt> 
<dd>: Prints version. [NA]</dd>
</dl> <h2>EXAMPLES</h2>
<p>Passing sequences via stdin:</p>
<dl> 
 
<dd>cat input.fa | kalign -f fasta &gt; out.afa</dd>
</dl>
<p>Combining multiple input files:</p>
<dl> 
 
<dd>kalign seqsA.fa seqsB.fa seqsC.fa -f fasta &gt; combined.afa</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006,2019,2020,2021 Timo Lassmann</p>
<p>This program comes with ABSOLUTELY NO WARRANTY; for details type: `kalign <b>-showw</b>'. <br/> This is free software, and you are welcome to redistribute it under certain conditions; consult the COPYING file for details.</p> <h3>Please cite:</h3>
<dl> 
 
<dd>Lassmann, Timo. &quot;Kalign 3: multiple sequence alignment of large data sets.&quot; Bioinformatics (2019) https://doi.org/10.1093/bioinformatics/btz795</dd>
</dl>
