---
title: "makehmmerdb(1)"
name: "makehmmerdb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makehmmerdb/"
description: "makehmmerdb – build nhmmer database from a sequence file"
---

<p>makehmmerdb – build nhmmer database from a sequence file</p>

 <h2>SYNOPSIS</h2>
<pre><code>makehmmerdb [options] seqfile binaryfile</code></pre><h2>DESCRIPTION</h2>
<p><b>makehmmerdb</b> is used to create a binary file from a DNA sequence file. This binary file may be used as a target database for the DNA search tool <b>nhmmer</b>. Using default settings in <b>nhmmer</b>, this yields a roughly 10-fold acceleration with small loss of sensitivity on benchmarks.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.    </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input <i>seqfile</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank.</b> Alignment formats also work; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>fasta</b> or <b>FASTA</b> both work).   </dd> 
<dt><b>--bin_length</b><i> &lt;n&gt;</i></dt> 
<dd>Bin length. The binary file depends on a data structure called the FM index, which organizes a permuted copy of the sequence in bins of length <i>&lt;n&gt;</i>. Longer bin length will lead to smaller files (because data is captured about each bin) and possibly slower query time. The default is 256. Much more than 512 may lead to notable reduction in speed.   </dd> 
<dt><b>--sa_freq</b><i> &lt;n&gt;</i></dt> 
<dd>Suffix array sample rate. The FM index structure also samples from the underlying suffix array for the sequence database. More frequent sampling (smaller value for <i>&lt;n&gt;</i>) will yield larger file size and faster search (until file size becomes large enough to cause I/O to be a bottleneck). The default value is 8. Must be a power of 2.   </dd> 
<dt><b>--block_size</b><i> &lt;n&gt;</i></dt> 
<dd>The input sequence is broken into blocks of size <i>&lt;n&gt;</i> million letters. An FM index is built for each block, rather than building an FM index for the entire sequence database. Default is 50. Larger blocks do not seem to yield substantial speed increase.    </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
