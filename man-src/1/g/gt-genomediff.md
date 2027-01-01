---
title: "gt-genomediff(1)"
name: "gt-genomediff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-genomediff/"
description: "gt-genomediff – Calculates Kr: pairwise distances between genomes."
---

<p>gt-genomediff – Calculates Kr: pairwise distances between genomes.</p> <h2>SYNOPSIS</h2>
<pre><code>gt genomediff [option ...] (INDEX | -indexname NAME SEQFILE SEQFILE [...])</code></pre><h2>DESCRIPTION</h2>
<p><b>-indextype</b> [<i>...</i>]</p>
<p>specify type of index, one of: esa|pck|encseq. Where encseq is an encoded sequence and an enhanced suffix array will be constructed only in memory. (default: encseq)</p>
<p><b>-indexname</b> [<i>string</i>]</p>
<p>Basename of encseq to construct. (default: undefined)</p>
<p><b>-unitfile</b> [<i>filename</i>]</p>
<p>specifies genomic units, see below for description. (default: undefined)</p>
<p><b>-mirrored</b> [<i>yes|no</i>]</p>
<p>virtually append the reverse complement of each sequence (default: no)</p>
<p><b>-pl</b> [<i>value</i>]</p>
<p>specify prefix length for bucket sort recommendation: use without argument; then a reasonable prefix length is automatically determined. (default: 0)</p>
<p><b>-dc</b> [<i>value</i>]</p>
<p>specify difference cover value (default: 0)</p>
<p><b>-memlimit</b> [<i>string</i>]</p>
<p>specify maximal amount of memory to be used during index construction (in bytes, the keywords <i>MB</i> and <i>GB</i> are allowed) (default: undefined)</p>
<p><b>-scan</b> [<i>yes|no</i>]</p>
<p>do not load esa index but scan it sequentially. (default: yes)</p>
<p><b>-thr</b> [<i>value</i>]</p>
<p>Threshold for difference (du, dl) in divergence calculation. default: 1e-9</p>
<p><b>-abs_err</b> [<i>value</i>]</p>
<p>absolute error for expected shulen calculation. default: 1e-5</p>
<p><b>-rel_err</b> [<i>value</i>]</p>
<p>relative error for expected shulen calculation. default: 1e-3</p>
<p><b>-M</b> [<i>value</i>]</p>
<p>threshold for minimum logarithm. default: DBL_MIN</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>The genomediff tool only accepts DNA input.</p>
<p>When used with sequence files or encseq, an enhanced suffix array will be built in memory. The ESA will not be created completely, but construction will use <i>-memlimit</i> as a threshold and build it partwise, calculating the Shu-length for each part.</p>
<p>File format for option <i>-unitfile</i> (in Lua syntax):</p>
 <pre>units = {
 genome1 = { &quot;path/file1.fa&quot;, &quot;file2.fa&quot; },
 genome2 = { &quot;file3.fa&quot;, &quot;path/file4.fa&quot; }
}</pre> <p>Give the path to the files as they were given to the encseq tool! You can use</p>
 <pre>$ gt encseq info INDEXNAME</pre> <p>to get a list of files in an encoded sequence.</p>
<p>Comment lines in Lua start with <i>--</i> and will be ignored.</p>
<p>See GTDIR/testdata/genomediff/unitfile1.lua for an example.</p>
<p>Options <i>-pl</i>, <i>-dc</i> and <i>-memlimit</i> are options to influence ESA construction.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;willrodt@zbh.uni-hamburg.de&gt;.</p>
