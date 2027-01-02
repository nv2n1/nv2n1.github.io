---
title: "hmmalign(1)"
name: "hmmalign"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmalign/"
description: "hmmalign – align sequences to a profile"
---

<p>hmmalign – align sequences to a profile</p>
 <h2>SYNOPSIS</h2>
<pre><code>hmmalign [options] hmmfile seqfile</code></pre><h2>DESCRIPTION</h2>
<p>Perform a multiple sequence alignment of all the sequences in <i>seqfile</i> by aligning them individually to the profile HMM in <i>hmmfile.</i> The new alignment is output to stdout.</p>

<p>The <i>hmmfile</i> should contain only a single profile. If it contains more, only the first profile in the file will be used.</p>

<p>Either <i>hmmfile</i> or <i>seqfile</i> (but not both) may be '-' (dash), which means reading this input from stdin rather than a file.</p>

<p>The sequences in <i>seqfile</i> are aligned in unihit local alignment mode. Therefore they should already be known to contain only a single domain (or a fragment of one). The optimal alignment may assign some residues as nonhomologous (N and C states), in which case these residues are still included in the resulting alignment, but shoved to the outer edges. To trim these unaligned nonhomologous residues from the result, see the <b>--trim</b> option.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the output alignment to file <i>&lt;f&gt;,</i> rather than to stdout.  </dd> 
<dt><b>--mapali</b><i> &lt;f&gt;</i></dt> 
<dd>Merge the existing alignment in file <i>&lt;f&gt;</i> into the result, where <i>&lt;f&gt;</i> is exactly the same alignment that was used to build the model in <i>hmmfile.</i> This is done using a map of alignment columns to consensus profile positions that is stored in the <i>hmmfile.</i> The multiple alignment in <i>&lt;f&gt;</i> will be exactly reproduced in its consensus columns (as defined by the profile), but the displayed alignment in insert columns may be altered, because insertions relative to a profile are considered by convention to be unaligned data.   </dd> 
<dt><b>--trim</b></dt> 
<dd>Trim nonhomologous residues (assigned to N and C states in the optimal alignments) from the resulting multiple alignment output.  </dd> 
<dt><b>--amino</b></dt> 
<dd>Assert that sequences in <i>seqfile</i> are protein, bypassing alphabet autodetection.  </dd> 
<dt><b>--dna</b></dt> 
<dd>Assert that sequences in <i>seqfile</i> are DNA, bypassing alphabet autodetection.  </dd> 
<dt><b>--rna</b></dt> 
<dd>Assert that sequences in <i>seqfile</i> are RNA, bypassing alphabet autodetection.   </dd> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input <i>seqfile</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank.</b> Alignment formats also work; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>fasta</b> or <b>FASTA</b> both work).  </dd> 
<dt><b>--outformat</b><i> &lt;s&gt;</i></dt> 
<dd>Write the output alignment in format <i>&lt;s&gt;</i>. Common choices for <i>&lt;s&gt;</i> include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. The string <i>&lt;s&gt;</i> is case-insensitive (<b>a2m</b> or <b>A2M</b> both work). Default is <b>stockholm</b>.    </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
