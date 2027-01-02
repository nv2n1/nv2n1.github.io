---
title: "pxmrcaname(1)"
name: "pxmrcaname"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxmrcaname/"
description: "pxmrcaname – label internal nodes with clade names"
---

<p>pxmrcaname – label internal nodes with clade names</p> <h2>SYNOPSIS</h2>
<pre><code>pxmrcaname [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Label internal nodes with clade names. This will take a newick- or nexus-formatted tree from a file or STDIN, and an MRCA file with format:</p>
<dl> 
 
<dd>MRCANAME = tip1 tip2 ...</dd>
</dl> <h3>If no MRCA file is present, internal nodes will be labelled:</h3>
<dl> 
 
<dd>px1, px2, ..., pxn</dd>
</dl>
<p>Output is written in newick format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input newick tree file, STDIN otherwise</dd> 
<dt><b>-m</b>, <b>--mrca</b>=<i>FILE</i></dt> 
<dd>file containing MRCA declarations</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output newick file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Stephen A. Smith (blackrim), Joseph W. Brown</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2024 FePhyFoFum License GPLv3</p>
