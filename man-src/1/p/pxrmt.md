---
title: "pxrmt(1)"
name: "pxrmt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxrmt/"
description: "pxrmt – remove tree tips by label"
---

<p>pxrmt – remove tree tips by label</p> <h2>SYNOPSIS</h2>
<pre><code>pxrmt [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Remove tree tips by label. This will take a newick- or nexus-formatted tree from a file or STDIN. Output is written in newick format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-n</b>, <b>--names</b>=<i>CSL</i></dt> 
<dd>names sep by commas (NO SPACES!)</dd> 
<dt><b>-f</b>, <b>--namesf</b>=<i>FILE</i></dt> 
<dd>names in a file (each on a line)</dd> 
<dt><b>-r</b>, <b>--regex</b>=<i>STRING</i></dt> 
<dd>match tip labels by a regular expression</dd> 
<dt><b>-c</b>, <b>--comp</b></dt> 
<dd>take the complement (i.e. remove any taxa not in list)</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>suppress warnings of missing tips</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output tree file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph W. Brown, Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2024 FePhyFoFum License GPLv3</p>
