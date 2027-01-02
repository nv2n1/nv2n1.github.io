---
title: "pxtgen(1)"
name: "pxtgen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxtgen/"
description: "pxtgen – generate all tree topologies for n taxa"
---

<p>pxtgen – generate all tree topologies for n taxa</p> <h2>SYNOPSIS</h2>
<pre><code>pxtgen [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate all tree topologies for n (&lt;= 10) taxa. Random tree samples are a-coming.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--ntax</b>=<i>INT</i></dt> 
<dd>number of taxa</dd> 
<dt><b>-r</b>, <b>--rooted</b></dt> 
<dd>whether generated trees are rooted (default: false)</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>give the number of possible trees for n taxa and exit</dd> 
<dt><b>-l</b>, <b>--label</b>=<i>STRING</i></dt> 
<dd>prefix label for taxon names (default: 't')</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph W. Brown</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2021-2024 FePhyFoFum License GPLv3</p>
