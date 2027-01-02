---
title: "map_coords(1)"
name: "map_coords"
section: "1"
letter: "m"
url: "/docs/linux/man/1-map_coords/"
description: "map_coords – Map coordinates from one genome to another using a Mercator multiple alignment"
---

<p>map_coords – Map coordinates from one genome to another using a Mercator multiple alignment</p> <h2>SYNOPSIS</h2>
<pre><code>map_coords [options] &lt;source genome&gt; &lt;chromosome&gt; &lt;start&gt; &lt;end&gt; &lt;strand&gt; &lt;target genome&gt;</code></pre><h2>DESCRIPTION</h2>
<p>map_coords from FSA 1.15.9</p>
<p>Map coordinates from one genome to another using a Mercator multiple alignment.</p> <h2>OPTIONS</h2>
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
</dl>
<p>Assumes that coordinates are 1-based and fully-closed, therefore representing the interval [start, end].</p>
<p>If requested, unmappable sequence will be truncated to the mappable portion; note that the truncation will favor the beginning of the requested sequence.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
