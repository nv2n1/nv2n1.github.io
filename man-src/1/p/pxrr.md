---
title: "pxrr(1)"
name: "pxrr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxrr/"
description: "pxrr – reroot (or unroot) a tree file and produce a newick"
---

<p>pxrr – reroot (or unroot) a tree file and produce a newick</p> <h2>SYNOPSIS</h2>
<pre><code>pxrr [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Reroot (or unroot) a tree file and produce a newick. This will take a newick- or nexus-formatted tree from a file or STDIN. Output is written in newick format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-g</b>, <b>--outgroups</b>=<i>CSL</i></dt> 
<dd>outgroup sep by commas (NO SPACES!)</dd> 
<dt><b>-f</b>, <b>--namesf</b>=<i>FILE</i></dt> 
<dd>outgroups in a file (each on a line)</dd> 
<dt><b>-r</b>, <b>--ranked</b></dt> 
<dd>turn on ordering of outgroups. will root on first one present</dd> 
<dt><b>-u</b>, <b>--unroot</b></dt> 
<dd>unroot the tree</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>do not error if outgroup(s) not found</dd> 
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
<p>Written by Stephen A. Smith (blackrim), Joseph W. Brown</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2024 FePhyFoFum License GPLv3</p>
