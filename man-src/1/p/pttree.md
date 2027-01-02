---
title: "pttree(1)"
name: "pttree"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pttree/"
description: "pttree – prints a quick overview of the contents of PyTables HDF5 files."
---

<p>pttree – prints a quick overview of the contents of PyTables HDF5 files.</p> <h2>SYNOPSIS</h2>
<pre><code>pttree [ OPTIONS ] filename[:nodepath]</code></pre><h2>DESCRIPTION</h2>
<p><b>pttree</b> is designed to give a quick overview of the contents of a PyTables HDF5 file by printing a depth-indented list of nodes, similar to the output of the Unix `tree` function. It can also display the size, shape and compression states of individual nodes, as well as summary information for the whole file. For a more verbose output (including metadata), see `ptdump`.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-L MAX_DEPTH, --max-level MAX_DEPTH</b></dt> 
<dd>maximum branch depth of tree to display (-1 == no limit)</dd> 
<dt><b>-S SORT_BY, --sort-by SORT_BY</b></dt> 
<dd>artificially order nodes, can be either &quot;size&quot;, &quot;name&quot; or &quot;none&quot;</dd> 
<dt><b>--print-size</b></dt> 
<dd>print size of each node/branch</dd> 
<dt><b>--no-print-size</b></dt> 
 
<dt><b>--print-shape</b></dt> 
<dd>print shape of each node</dd> 
<dt><b>--no-print-shape</b></dt> 
 
<dt><b>--print-compression</b></dt> 
<dd>print compression library(level) for each compressed node</dd> 
<dt><b>--no-print-compression</b></dt> 
 
<dt><b>--print-percent</b></dt> 
<dd>print size of each node as a % of the total tree size on disk</dd> 
<dt><b>--no-print-percent</b></dt> 
 
<dt><b>--use-si-units</b></dt> 
<dd>report sizes in SI units (1 MB == 10^6 B)</dd> 
<dt><b>--use-binary-units</b></dt> 
<dd>report sizes in binary units (1 MiB == 2^20 B)</dd> 
<dt><b>-h</b></dt> 
<dd>Print help on usage.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ptdump</b>(1). <br/> These utilities are documented fully by <i>PyTables user's manual</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Antonio Valentino &lt;antonio.valentino@tiscali.it&gt;.</p>
