---
title: "pxstrec(1)"
name: "pxstrec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxstrec/"
description: "pxstrec – conduct state reconstruction analyses"
---

<p>pxstrec – conduct state reconstruction analyses</p> <h2>SYNOPSIS</h2>
<pre><code>pxstrec [OPTIONS]... FILES</code></pre><h2>DESCRIPTION</h2>
<p>This will conduct state reconstruction analyses.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--dataf</b>=<i>FILE</i></dt> 
<dd>input data file</dd> 
<dt><b>-w</b>, <b>--datawide</b></dt> 
<dd>data is in wide format so (001 instead of 2)</dd> 
<dt><b>-z</b>, <b>--dataz</b></dt> 
<dd>data is in probability format (0,1,0,0)</dd> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file</dd> 
<dt><b>-c</b>, <b>--conf</b>=<i>FILE</i></dt> 
<dd>configuration file</dd>
</dl>
<p><b>-n</b>, <b>--outstnum</b>=<i>FILE</i> output file for stochastic mapping number</p>
<p><b>-a</b>, <b>--outstnumany</b>=<i>FILE</i> output file for stochastic mapping number any</p>
<p><b>-m</b>, <b>--outsttim</b>=<i>FILE</i> output file for stochastic mapping duration</p>
<dl> 
<dt><b>-p</b>, <b>--periods</b>=<i>NUMS</i></dt> 
<dd>comma separated times</dd> 
<dt><b>-l</b>, <b>--logf</b>=<i>FILE</i></dt> 
<dd>log file, STOUT otherwise</dd> 
<dt><b>-o</b>, <b>--outanc</b>=<i>FILE</i></dt> 
<dd>output file for ancestral calc</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>less verbose output (default: false)</dd> 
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
