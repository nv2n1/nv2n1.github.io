---
title: "otfmerge-mpi(1)"
name: "otfmerge-mpi"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfmerge-mpi/"
description: "otfmerge – Change the number of streams for an OTF trace"
---

<p>otfmerge – Change the number of streams for an OTF trace</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>otfmerge - Change the number of streams for an existing OTF trace.</dd> 
 
<dd>Syntax: otfmerge [options] &lt;input file name&gt;</dd> 
 
<dd>options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message</dd> 
<dt><b>-V</b></dt> 
<dd>show OTF version</dd> 
<dt><b>-p</b></dt> 
<dd>show progress</dd> 
<dt><b>-n</b> &lt;n&gt;</dt> 
<dd>set number of streams for output set this to 0 for using one stream per process (default: 1)</dd> 
<dt><b>-f</b> &lt;n&gt;</dt> 
<dd>max. number of filehandles available per rank</dd> 
<dt><b>-o</b> &lt;name&gt;</dt> 
<dd>namestub of the output file (default: out)</dd> 
<dt><b>-rb</b> &lt;size&gt;</dt> 
<dd>set buffersize of the reader (for each rank)</dd> 
<dt><b>-wb</b> &lt;size&gt;</dt> 
<dd>set buffersize of the writer (for each rank)</dd> 
<dt><b>-z</b> &lt;zlevel&gt;</dt> 
<dd>write compressed output zlevel reaches from 0 to 9 where 0 is no compression and 9 is the highest level</dd> 
<dt><b>--stats</b></dt> 
<dd>cover statistics too</dd> 
<dt><b>--snaps</b></dt> 
<dd>cover snapshots too</dd> 
<dt><b>--long</b></dt> 
<dd>write long OTF format</dd>
</dl>
