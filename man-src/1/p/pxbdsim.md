---
title: "pxbdsim(1)"
name: "pxbdsim"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxbdsim/"
description: "pxbdsim – birth-death tree simulator"
---

<p>pxbdsim – birth-death tree simulator</p> <h2>SYNOPSIS</h2>
<pre><code>pxbdsim [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Birth-death tree simulator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--extant</b>=<i>INT</i></dt> 
<dd>number of extant species, alt to time</dd> 
<dt><b>-t</b>, <b>--time</b>=<i>DOUBLE</i></dt> 
<dd>timespan of simulation (age of root), alt to extant</dd> 
<dt><b>-b</b>, <b>--birth</b>=<i>DOUBLE</i></dt> 
<dd>birth rate, default=1</dd> 
<dt><b>-d</b>, <b>--death</b>=<i>DOUBLE</i></dt> 
<dd>death rate, default=0</dd> 
<dt><b>-n</b>, <b>--nreps</b>=<i>INT</i></dt> 
<dd>number of replicates, default=1</dd> 
<dt><b>-s</b>, <b>--showextinct</b></dt> 
<dd>show lineages that went extinct, default=false</dd> 
<dt><b>-x</b>, <b>--seed</b>=<i>INT</i></dt> 
<dd>random number seed, clock otherwise</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print per-tree simulation summary (to cerr)</dd> 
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
<p>Written by Stephen A. Smith (blackrim), Joseph W. Brown</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2024 FePhyFoFum License GPLv3</p>
