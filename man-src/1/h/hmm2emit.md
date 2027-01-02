---
title: "hmm2emit(1)"
name: "hmm2emit"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm2emit/"
description: "hmm2emit reads an HMM file from hmmfile containing one or more HMMs, and generates a number of sequences from each HMM; or, if the -c option is selected, generate a single..."
---

<dl> 
<dt>hmm2emit - generate sequences from a profile HMM</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hmm2emit [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hmm2emit</b> reads an HMM file from <i>hmmfile</i> containing one or more HMMs, and generates a number of sequences from each HMM; or, if the <b>-c</b> option is selected, generate a single majority-rule consensus. This can be useful for various applications in which one needs a simulation of sequences consistent with a sequence family consensus.</p>

<p>By default, <b>hmm2emit</b> generates 10 sequences and outputs them in FASTA (unaligned) format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Write the generated sequences in an aligned format (SELEX) rather than FASTA.  </dd> 
<dt><b>-c</b></dt> 
<dd>Predict a single majority-rule consensus sequence instead of sampling sequences from the HMM's probability distribution. Highly conserved residues (p &gt;= 0.9 for DNA, p &gt;= 0.5 for protein) are shown in upper case; others are shown in lower case. Some insert states may become part of the majority rule consensus, because they are used in &gt;= 50% of generated sequences; when this happens, insert-generated residues are simply shown as &quot;x&quot;.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-n</b><i> &lt;n&gt;</i></dt> 
<dd>Generate <i>&lt;n&gt;</i> sequences. Default is 10.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Save the synthetic sequences to file <i>&lt;f&gt;</i> rather than writing them to stdout.  </dd> 
<dt><b>-q</b></dt> 
<dd>Quiet; suppress all output except for the sequences themselves. Useful for piping or directing the output.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Set the random seed to <i>&lt;n&gt;,</i> where <i>&lt;n&gt;</i> is a positive integer. The default is to use <b>time()</b> to generate a different seed for each run, which means that two different runs of <b>hmm2emit</b> on the same HMM will give slightly different results. You can use this option to generate reproducible results.    </dd>
</dl> <h2>SEE ALSO</h2>
<p>Master man page, with full list of and guide to the individual man pages: see <b>hmmer2(1).</b></p>
<p>For complete documentation, see the user guide (ftp://selab.janelia.org/pub/software/hmmer/2.3.2/Userguide.pdf); or see the HMMER web page, http://hmmer.janelia.org/.</p>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 1992-2003 HHMI/Washington University School of Medicine.
Freely distributed under the GNU General Public License (GPL).</pre>
<p>See the file COPYING in your distribution for details on redistribution conditions.</p>
 <h2>AUTHOR</h2>
<pre>Sean Eddy
HHMI/Dept. of Genetics
Washington Univ. School of Medicine
4566 Scott Ave.
St Louis, MO 63110 USA
http://www.genetics.wustl.edu/eddy/</pre>
