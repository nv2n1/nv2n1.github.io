---
title: "pxnw(1)"
name: "pxnw"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxnw/"
description: "pxnw – conduct Needleman-Wunsch analysis for all the seqs in a file"
---

<p>pxnw – conduct Needleman-Wunsch analysis for all the seqs in a file</p> <h2>SYNOPSIS</h2>
<pre><code>pxnw [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Conduct Needleman-Wunsch analysis for all the seqs in a file. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN. Output is a list of the scores and distances (and the alignments if asked).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input sequence file, STDIN otherwise</dd> 
<dt><b>-a</b>, <b>--outalnf</b>=<i>FILE</i></dt> 
<dd>output sequence file, won't output otherwise</dd> 
<dt><b>-t</b>, <b>--seqtype</b>=<i>INT</i></dt> 
<dd>sequence type, default=DNA (DNA=0,AA=1)</dd> 
<dt><b>-m</b>, <b>--matrix</b>=<i>FILE</i></dt> 
<dd>scoring matrix, default DNA=EDNAFULL, AA=BLOSUM62</dd> 
<dt><b>-n</b>, <b>--nthreads</b>=<i>INT</i></dt> 
<dd>number of threads (open mp), default=2</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>make the output more verbose, turns off parallel</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output score/distance file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2024 FePhyFoFum License GPLv3</p>
