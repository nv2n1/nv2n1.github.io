---
title: "pxrevcomp(1)"
name: "pxrevcomp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxrevcomp/"
description: "pxrevcomp – reverse complement sequences"
---

<p>pxrevcomp – reverse complement sequences</p> <h2>SYNOPSIS</h2>
<pre><code>pxrevcomp [OPTIONS]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Reverse complement sequences. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN. Results are written in fasta format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input sequence file, STDIN otherwise</dd> 
<dt><b>-i</b>, <b>--ids</b>=<i>IDS</i></dt> 
<dd>a comma sep list of ids to flip (NO SPACES!)</dd> 
<dt><b>-g</b>, <b>--guess</b></dt> 
<dd>EXPERIMENTAL: guess whether there are seqs that need to be rev comp. uses edlib library on first seq</dd> 
<dt><b>-p</b>, <b>--pguess</b></dt> 
<dd>EXPERIMENTAL: progressively guess</dd> 
<dt><b>-m</b>, <b>--sguess</b></dt> 
<dd>EXPERIMENTAL: sampled guess</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output sequence file, STOUT otherwise</dd> 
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
<p>Copyright © 2017-2024 FePhyFoFum License GPLv3</p>
