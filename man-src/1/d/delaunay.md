---

title: "delaunay(1)"
name: "delaunay"
section: "1"
letter: "d"
url: "/docs/linux/man/1-delaunay/"
description: "delaunay – constructs the constrained Delaunay triangulation of the input"
---

<p>delaunay – constructs the constrained Delaunay triangulation of the input</p>
 <h2>SYNOPSIS</h2>
<pre><code>delaunay [OPTIONS] &lt; file.gts</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>delaunay</b> command. This command constructs the constrained Delaunay triangulation of the input</p>
 <h2>OPTIONS</h2>
<p>This program follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-b</b>, <b>--hull</b></dt> 
<dd>Do not keep convex hull.</dd> 
<dt><b>-e</b>, <b>--noconst</b></dt> 
<dd>Do not add constrained edges.</dd> 
<dt><b>-S</b>, <b>--split</b></dt> 
<dd>Split constraints (experimental).</dd> 
<dt><b>-H</b>, <b>--holes</b></dt> 
<dd>Remove holes from the triangulation.</dd> 
<dt><b>-d</b>, <b>--duplicates</b></dt> 
<dd>Remove duplicate vertices.</dd> 
<dt><b>-r</b>, <b>--randomize</b></dt> 
<dd>Shuffle input vertex list.</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Check Delaunay property.</dd> 
<dt><b>-f </b><i>FNAME, </i><b>--files=</b><i>FNAME</i></dt> 
<dd>Generate evolution files.</dd> 
<dt><b>-o</b>, <b>--conform</b></dt> 
<dd>Generate conforming triangulation.</dd> 
<dt><b>-s </b><i>N, </i><b>--steiner=</b><i>N</i></dt> 
<dd>Maximum number of Steiner points for conforming triangulation (default is no limit).</dd> 
<dt><b>-q </b><i>Q, </i><b>--quality=</b><i>Q</i></dt> 
<dd>Set the minimum acceptable face quality.</dd> 
<dt><b>-a </b><i>A, </i><b>--area=</b><i>A</i></dt> 
<dd>Set the maximum acceptable face area.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print statistics about the triangulation.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>delaunay was written by Stephane Popinet &lt;popinet@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
