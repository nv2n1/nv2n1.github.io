---
title: "pxcontrates(1)"
name: "pxcontrates"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxcontrates/"
description: "pxcontrates – continuous character rate estimation with Brownian and OU"
---

<p>pxcontrates – continuous character rate estimation with Brownian and OU</p> <h2>SYNOPSIS</h2>
<pre><code>pxcontrates [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Continuous character rate estimation with Brownian and OU. This will take fasta, phylip, and nexus formats from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--charf</b>=<i>FILE</i></dt> 
<dd>input character file, STDIN otherwise</dd> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-a</b>, <b>--analysis</b>=<i>NUM</i></dt> 
<dd>analysis type (0=anc[DEFAULT], 1=ratetest)</dd> 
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
<p>Copyright © 2013-2024 FePhyFoFum License GPLv3</p>
