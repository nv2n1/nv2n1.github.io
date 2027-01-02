---
title: "trees-bootstrap(1)"
name: "trees-bootstrap"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trees-bootstrap/"
description: "trees-bootstrap – Compare support for partitions between different files."
---

<p><b>trees-bootstrap</b> - Compare support for partitions between different files.</p> <h2>SYNOPSIS</h2>
<pre><code>trees-bootstrap file1 [file2 ... ] –predicates predicate file [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Compare support for partitions between different files.</p> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message.</dd> 
<dt><b>-s</b> <i>arg</i> (=10%), <b>–skip</b> <i>arg</i> (=10%)</dt> 
<dd>Number of trees to skip.</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–until</b> <i>arg</i></dt> 
<dd>Read until this number of trees.</dd> 
<dt><b>-m</b> <i>arg</i>, <b>–max</b> <i>arg</i></dt> 
<dd>Thin tree samples down to this number of trees.</dd> 
<dt><b>-x</b> <i>arg</i>, <b>–subsample</b> <i>arg</i></dt> 
<dd>Factor by which to sub-sample.</dd> 
<dt><b>–predicates</b> <i>arg</i></dt> 
<dd>Predicates to examine.</dd> 
<dt><b>–min-support</b> <i>arg</i> (=0.1)</dt> 
<dd>Minimum value of predicates to consider interesting..</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>BLOCK BOOTSTRAP OPTIONS:</h2>
<dl> 
<dt><b>–bootstrap</b></dt> 
<dd>Do block bootstrapping to get a CI on the posterior probabilities.</dd> 
<dt><b>–samples</b> <i>arg</i> (=10000)</dt> 
<dd>Number of bootstrap samples.</dd> 
<dt><b>–pseudocount</b> <i>arg</i> (=1)</dt> 
<dd>Extra 0/1 to add to bootstrap samples.</dd> 
<dt><b>–blocksize</b> <i>arg</i></dt> 
<dd>Block size to use in block boostrap.</dd> 
<dt><b>–seed</b> <i>arg</i></dt> 
<dd>Random seed.</dd>
</dl> <h2>REPORTING OPTIONS:</h2>
<dl> 
<dt><b>–separation</b> <i>arg</i> (=0)</dt> 
<dd>Only report trees/partitions if they differ by this many LODs</dd> 
<dt><b>–confidence</b> <i>arg</i> (=0.95)</dt> 
<dd>Width of confidence intervals</dd> 
<dt><b>–LOD-table</b> <i>arg</i></dt> 
<dd>Write the partitions LOD10’s to a file.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
