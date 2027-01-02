---
title: "delta-filter(1)"
name: "delta-filter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-delta-filter/"
description: "delta-filter – read a delta alignment file from either nucmer or promer and filters the alignments"
---

<p>delta-filter – read a delta alignment file from either nucmer or promer and filters the alignments</p> <h2>SYNOPSIS</h2>
<pre><code>delta-filter [options]&lt;deltafile&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b><b>-1</b></b></dt> 
<dd>1-to-1 alignment allowing for rearrangements (intersection of <b>-r</b> and <b>-q</b> alignments)</dd> 
<dt><b>-g</b></dt> 
<dd>1-to-1 global alignment not allowing rearrangements</dd> 
<dt><b>-h</b></dt> 
<dd>Display help information</dd> 
<dt><b>-i</b> float</dt> 
<dd>Set the minimum alignment identity [0, 100], default 0</dd> 
<dt><b>-l</b> int</dt> 
<dd>Set the minimum alignment length, default 0</dd> 
<dt><b>-m</b></dt> 
<dd>Many-to-many alignment allowing for rearrangements (union of <b>-r</b> and <b>-q</b> alignments)</dd> 
<dt><b>-q</b></dt> 
<dd>Maps each position of each query to its best hit in the reference, allowing for reference overlaps</dd> 
<dt><b>-r</b></dt> 
<dd>Maps each position of each reference to its best hit in the query, allowing for query overlaps</dd> 
<dt><b>-u</b> float Set the minimum alignment uniqueness, i.e. percent of</dt> 

<dd>the alignment matching to unique reference AND query sequence [0, 100], default 0</dd></dl>
<dl> 
<dt><b>-o</b> float</dt> 
<dd>Set the maximum alignment overlap for <b>-r</b> and <b>-q</b> options as a percent of the alignment length [0, 100], default 100</dd> 
<dt><b>-v</b></dt> 
<dd>Print the discarded alignments instead of those that pass filters</dd> 
<dt><b>-b</b></dt> 
<dd>Maps duplications (XOR of <b>-r</b> and <b>-q</b> alignments, one or the other but not both)</dd>
</dl>
<p>Reads a delta alignment file from either nucmer or promer and filters the alignments based on the command-line switches, leaving only the desired alignments which are output to stdout in the same delta format as the input. For multiple switches, order of operations is as follows: <b>-i</b> <b>-l</b> <b>-u</b> <b>-q</b> <b>-r</b> <b>-g</b> <b>-m</b> <b>-1</b> <b>-b</b>. If an alignment is excluded by a preceding operation, it will be ignored by the succeeding operations.</p>
<p>An important distinction between the <b>-g</b> option and the <b>-1</b> and <b>-m</b> options is that <b>-g</b> requires the alignments to be mutually consistent in their order, while the <b>-1</b> and <b>-m</b> options are not required to be mutually consistent and therefore tolerate translocations, inversions, etc. In general cases, the <b>-m</b> option is the best choice, however <b>-1</b> can be handy for applications such as SNP finding which require a 1-to-1 mapping. Finally, for mapping query contigs, or sequencing reads, to a reference genome, use <b>-q</b>. The duplications printed with the <b>-b</b> option are <b>-r</b> and <b>-q</b> alignments that are not present in the 1-to-1 alignment. These alignments are also the difference between the <b>-1</b> and <b>-m</b> alignments</p> <h2>SEE ALSO</h2>
<p>The <b>-b</b> option originates from mugsy that provides a code copy of mummer with additional patches. The source can be found in SVN svn://svn.code.sf.net/p/mugsy/code/trunk</p>
