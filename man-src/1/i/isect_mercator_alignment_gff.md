---
title: "isect_mercator_alignment_gff(1)"
name: "isect_mercator_alignment_gff"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isect_mercator_alignment_gff/"
description: "isect_mercator_alignment_gff – Extracts subalignments from a Mercator multiple alignment for the features in the GFF file"
---

<p>isect_mercator_alignment_gff – Extracts subalignments from a Mercator multiple alignment for the features in the GFF file</p> <h2>SYNOPSIS</h2>
<pre><code>isect_mercator_alignment_gff [options] &lt;genome&gt; &lt;GFF file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>isect_mercator_alignment_gff from FSA 1.15.9</p>
<p>Extracts subalignments from a Mercator multiple alignment for the features in the GFF file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show version information</dd> 
<dt><b>-t</b>, <b>--type</b> &lt;string&gt;</dt> 
<dd>only look at features of particular type</dd> 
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
<dt><b>-e</b>, <b>--verbose</b></dt> 
<dd>report progress</dd>
</dl>
<p>PLEASE NOTE: While this program is reasonably fast if the GFF is properly ordered by chromosome and the start and end coordinates of features, it will be *very slow* if the GFF is not sorted. Assumes that the &quot;seqid&quot; or &quot;name&quot; field (the first field) of the GFF entries holds the chromosome name.</p>
<p>Note that the GFF specification defines coordinates to be 1-based and fully-closed, therefore representing the interval [start, end]. Conformance to this specification is assumed internally.</p>
<p>If requested, unmappable sequence will be truncated to the mappable portion; note that the truncation will favor the beginning of the requested sequence.</p>
<p>If a GFF feature is on the - strand, then the corresponding subalignment will be reverse-complemented.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
