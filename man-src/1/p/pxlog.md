---
title: "pxlog(1)"
name: "pxlog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxlog/"
description: "pxlog – MCMC log file manipulator"
---

<p>pxlog – MCMC log file manipulator</p> <h2>SYNOPSIS</h2>
<pre><code>pxlog [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>MCMC log file manipulator. Can combine and resample parameters or trees across files. Log files need not contain the same number of samples. Input files may be indicated using wildcards e.g. '*.trees' Parameter log files are expected to be whitespace delimited. *NOTE* All values are in terms of number of SAMPLES (NOT generations).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--parmf</b>=<i>FILE</i></dt> 
<dd>input parameter log file(s)</dd> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree log file(s)</dd> 
<dt><b>-b</b>, <b>--burnin</b>=<i>INT</i></dt> 
<dd>number of samples to exclude at the beginning of a file</dd> 
<dt><b>-n</b>, <b>--thin</b>=<i>INT</i></dt> 
<dd>interval of resampling</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>calculate log file attributes and exit</dd> 
<dt><b>-s</b>, <b>--summarize</b></dt> 
<dd>summary statistics of samples (parameter logs only)</dd> 
<dt><b>-c</b>, <b>--columns</b></dt> 
<dd>print out column names (parameter logs only)</dd> 
<dt><b>-d</b>, <b>--delete</b>=<i>CSL</i></dt> 
<dd>delete parm columns by 1-index sep by commas (NO SPACES!)</dd> 
<dt><b>-k</b>, <b>--keep</b>=<i>CSL</i></dt> 
<dd>keep only parm columns by 1-index sep by commas (NO SPACES!)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>make the output more verbose</dd> 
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
<p>Copyright © 2016-2024 FePhyFoFum License GPLv3</p>
