---
title: "csb-csfrag(1)"
name: "csb-csfrag"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-csfrag/"
description: "csb-csfrag – build a dynamic library of analogous fragments"
---

<p>csb-csfrag – build a dynamic library of analogous fragments</p> <h2>DESCRIPTION</h2>
<p>usage: csb-csfrag [-h] <b>-d</b> DATABASE <b>-s</b> SHIFTS [-w WINDOW] [-t TOP] [-c CPU]</p>
<dl> 
 
<dd>[-v VERBOSITY] [-o OUTPUT] [-f] QUERY</dd>
</dl>
<p>CSfrag: build a dynamic library of analogous fragments, given a list of assigned chemical shifts.</p> <h3>positional arguments:</h3>
<dl> 
<dt>QUERY</dt> 
<dd>query sequence (FASTA file)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b> DATABASE, <b>--database</b> DATABASE</dt> 
<dd>PDBS25 database directory (containing PDBS25cs.scs)</dd> 
<dt><b>-s</b> SHIFTS, <b>--shifts</b> SHIFTS</dt> 
<dd>assigned chemical shifts table (NMR STAR file fragment)</dd> 
<dt><b>-w</b> WINDOW, <b>--window</b> WINDOW</dt> 
<dd>sliding window size (default=8)</dd> 
<dt><b>-t</b> TOP, <b>--top</b> TOP</dt> 
<dd>maximum number per starting position (default=25)</dd> 
<dt><b>-c</b> CPU, <b>--cpu</b> CPU</dt> 
<dd>maximum degree of parallelism (default=4)</dd> 
<dt><b>-v</b> VERBOSITY, <b>--verbosity</b> VERBOSITY</dt> 
<dd>verbosity level (default=1)</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>output directory (default=.)</dd> 
<dt><b>-f</b>, <b>--filtered-map</b></dt> 
<dd>make an additional filtered fragment map of centroids (default=False)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
