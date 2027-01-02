---
title: "TMalign(1)"
name: "tmalign"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmalign/"
description: "TMalign – protein structure alignment"
---

<p>TMalign – protein structure alignment</p> <h2>SYNOPSIS</h2>
<pre><code>TMalign structure.pdbtarget.pdb[options]</code></pre><h2>DESCRIPTION</h2>
<p>TMalign performs a structural alignment of proteins. The alignment is scored by the TM-score algorithm.</p>
 <h2>OPTIONS</h2>
<p>When started with no options, a summary of commands is given. With two protein structures presented as arguments, the TM-score uses the length of the second protein to be normalised. The final structural alignment is invariant to any of the options below.</p>
<dl> 
<dt><b>-L</b></dt> 
<dd><i>number</i> normalises TM-score by an assigned length (in aa)</dd> 
<dt><b>-a</b></dt> 
<dd>normalises TM-score by the average length of the two structures</dd> 
<dt><b>-b</b></dt> 
<dd>normalises TM-score by the length of the shorter of the two structures</dd> 
<dt><b>-c</b></dt> 
<dd>normalises TM-score by the length of the longer of the two structures  </dd> 
<dt><b>-o</b></dt> 
<dd><i>filename</i> Run TM-align and output the superposition to 'filename.sup' and 'filename.sup_all'. The output files serve as scripts to the program <i>rasmol.</i> To view the superimposed structures of the aligned regions call <br/> 'rasmol -script TM.sup' To view the superimposed structures of all regions <br/> 'rasmol -script TM.sup_all'.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>http://zhang.bioinformatics.ku.edu/TM-align/,</b> <b><a href="/docs/linux/man/1-rasmol/">rasmol</a>(1)</b> <br/> When using this proram and for more detailed information, please refer to the publication in <i>Nucleic</i>Acids<i>Res.</i> (2005) Volume 33 page 2303ff. by Zhang and Skolnick.</p>
 <h2>AUTHOR</h2>
<p>tm-align was written by Zhang and Skolnick.</p>
<p>This manual page was written by Steffen Moeller &lt;moeller@debian.org&gt;, for the Debian project (but may be used by others).</p>
