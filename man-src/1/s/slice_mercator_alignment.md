---
title: "slice_mercator_alignment(1)"
name: "slice_mercator_alignment"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slice_mercator_alignment/"
description: "slice_mercator_alignment – Extracts the corresponding subalignment from a Mercator multiple alignment"
---

<p>slice_mercator_alignment – Extracts the corresponding subalignment from a Mercator multiple alignment</p> <h2>SYNOPSIS</h2>
<pre><code>slice_mercator_alignment [options] &lt;genome&gt; &lt;chromosome&gt; &lt;start&gt; &lt;end&gt; &lt;strand&gt;</code></pre><h2>DESCRIPTION</h2>
<p>slice_mercator_alignment from FSA 1.15.9</p>
<p>Extracts the corresponding subalignment from a Mercator multiple alignment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this message</dd> 
<dt><b>-D</b>, <b>--data</b> &lt;directory&gt;</dt> 
<dd>path to map, genome and alignment files</dd> 
<dt><b>-M</b>, <b>--map</b> &lt;directory&gt;</dt> 
<dd>path to map and genome files</dd> 
<dt><b>-A</b>, <b>--align</b> &lt;directory&gt;</dt> 
<dd>path to alignment files</dd> 
<dt><b>-L</b>, <b>--lazy</b></dt> 
<dd>warn, rather than die, if the subalignment can't be obtained</dd> 
<dt><b>-U</b>, <b>--truncate</b></dt> 
<dd>truncate unmappable sequence (rather than skipping) and show truncated subalignment</dd> 
<dt><b>-s</b>, <b>--stockholm</b></dt> 
<dd>use and display Stockholm-format alignments with conservation statistics (default is multi-FASTA)</dd> 
<dt><b>-0</b>, <b>--zerobased</b></dt> 
<dd>coordinates are 0-based (default is 1-based)</dd> 
<dt><b>-o</b>, <b>--halfopen</b></dt> 
<dd>end coordinate is open, i.e., [start, end)</dd>
</dl>
<p>Assumes that coordinates are 1-based and fully-closed, therefore representing the interval [start, end].</p>
<p>If requested, unmappable sequence will be truncated to the mappable portion; note that the truncation will favor the beginning of the requested sequence.</p>
<p>If the requested sequence is on the - strand, then the corresponding subalignment will be reverse-complemented.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
