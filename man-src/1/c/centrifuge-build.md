---
title: "centrifuge-build(1)"
name: "centrifuge-build"
section: "1"
letter: "c"
url: "/docs/linux/man/1-centrifuge-build/"
description: "centrifuge-build – building index on all complete bacterial and viral genomes"
---

<p>centrifuge-build – building index on all complete bacterial and viral genomes</p> <h2>SYNOPSIS</h2>
<pre><code>centrifuge-build [options]* --conversion-table &lt;table file&gt; --taxonomy-tree &lt;taxonomy tree file&gt; &lt;reference_in&gt; &lt;cf_index_base&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Centrifuge version 1.0.3-beta by Daehwan Kim (infphilo@gmail.com, http://www.ccb.jhu.edu/people/infphilo)</p>
<dl> 
<dt>reference_in</dt> 
<dd>comma-separated list of files with ref sequences</dd> 
<dt>centrifuge_index_base</dt> 
<dd>write cf data to files with this dir/basename</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>reference sequences given on cmd line (as &lt;reference_in&gt;)</dd> 
<dt><b>--large-index</b></dt> 
<dd>force generated index to be 'large', even if ref has fewer than 4 billion nucleotides</dd> 
<dt><b>-a</b>/--noauto</dt> 
<dd>disable automatic <b>-p</b>/--bmax/--dcv memory-fitting</dd> 
<dt><b>--bmax</b> &lt;int&gt;</dt> 
<dd>max bucket sz for blockwise suffix-array builder</dd> 
<dt><b>--bmaxdivn</b> &lt;int&gt;</dt> 
<dd>max bucket sz as divisor of ref len (default: 4)</dd> 
<dt><b>--dcv</b> &lt;int&gt;</dt> 
<dd>diff-cover period for blockwise (default: 1024)</dd> 
<dt><b>--nodc</b></dt> 
<dd>disable diff-cover (algorithm becomes quadratic)</dd> 
<dt><b>-r</b>/--noref</dt> 
<dd>don't build .3/.4.bt2 (packed reference) portion</dd> 
<dt><b>-3</b>/--justref</dt> 
<dd>just build .3/.4.bt2 (packed reference) portion</dd> 
<dt><b>-o</b>/--offrate &lt;int&gt;</dt> 
<dd>SA is sampled every 2^offRate BWT chars (default: 5)</dd> 
<dt><b>-t</b>/--ftabchars &lt;int&gt;</dt> 
<dd># of chars consumed in initial lookup (default: 10)</dd> 
<dt><b>--conversion-table</b> &lt;file name&gt;</dt> 
<dd>a table that converts any id to a taxonomy id</dd> 
<dt><b>--taxonomy-tree</b></dt> 
<dd>&lt;file name&gt; taxonomy tree</dd> 
<dt><b>--name-table</b></dt> 
<dd>&lt;file name&gt; names corresponding to taxonomic IDs</dd> 
<dt><b>--size-table</b></dt> 
<dd>&lt;file name&gt; table of contig (or genome) sizes</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator</dd> 
<dt><b>-q</b>/--quiet</dt> 
<dd>verbose output (for debugging)</dd> 
<dt><b>-p</b>/--threads &lt;int&gt;</dt> 
<dd>number of alignment threads to launch (1)</dd> 
<dt><b>--kmer-count</b> &lt;int&gt;</dt> 
<dd>k size for counting the number of distinct k-mer</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print detailed description of tool and its options</dd> 
<dt><b>--usage</b></dt> 
<dd>print this usage message</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
