---
title: "map_gff_coords(1)"
name: "map_gff_coords"
section: "1"
letter: "m"
url: "/docs/linux/man/1-map_gff_coords/"
description: "map_gff_coords – Map coordinates of GFF features from one genome to another using a Mercator multiple alignment"
---

<p>map_gff_coords – Map coordinates of GFF features from one genome to another using a Mercator multiple alignment</p> <h2>SYNOPSIS</h2>
<pre><code>map_gff_coords [options] &lt;source genome&gt; &lt;source GFF file&gt; &lt;target genome&gt;</code></pre><h2>DESCRIPTION</h2>
<p>map_gff_coords from FSA 1.15.9</p>
<p>Map coordinates of GFF features from one genome to another using a Mercator multiple alignment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this message</dd> 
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
<dt><b>-f</b>, <b>--force-entry</b></dt> 
<dd>if a feature can't be mapped, then add an empty entry to the GFF file (rather than skipping it entirely); implies <b>--lazy</b></dd> 
<dt><b>-e</b>, <b>--verbose</b></dt> 
<dd>report progress</dd>
</dl>
<p>PLEASE NOTE: While this program is reasonably fast if the GFF is properly ordered by chromosome and the start and end coordinates of features, it will be *very slow* if the GFF is not sorted. Assumes that the &quot;seqid&quot; or &quot;name&quot; field (the first field) of the GFF entries holds the chromosome name.</p>
<p>Note that the GFF specification defines coordinates to be 1-based and fully-closed, therefore representing the interval [start, end]. Conformance to this specification is assumed internally.</p>
<p>If requested, unmappable sequence will be truncated to the mappable portion; note that the truncation will favor the beginning of the requested sequence.</p>
<p>If a GFF feature is on the + strand for the source genome but the corresponding homologous region in the target genome is on the - strand, then the mapped GFF feature will be reported as on the - strand.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
