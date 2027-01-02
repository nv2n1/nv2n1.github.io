---
title: "shapeindex(1)"
name: "shapeindex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shapeindex/"
description: "shapeindex – program to creates file system based index for ESRI shapefiles"
---

<p>shapeindex – program to creates file system based index for ESRI shapefiles</p> <h2>SYNOPSIS</h2>
<pre><code>shapeindex [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>shapeindex</b> command.</p>
<p><b>shapeindex</b> is a program that creates file system based index (*.index) for ESRI shapefiles. These files are used for fast 'in box' queries on large shapefiles.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>--shape-index</b></dt> 
<dd>Index individual shape parts (default: no)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Show verbose output.</dd> 
<dt><b>-d, --depth [arg]</b></dt> 
<dd>Specify maximum tree depth (default 8)</dd> 
<dt><b>-r, --ratio [arg]</b></dt> 
<dd>Specify split ratio (default 0.55)</dd> 
<dt><b>--shape_files [file1 file2..fileN]</b></dt> 
<dd>Specify shape files to index</dd>
</dl> <h2>AUTHOR</h2>
<p>shapeindex was written by Artem Pavlenko.</p>
<p>This manual page was written by Dominic Hargreaves &lt;dom@earth.li&gt;, for the Debian project (but may be used by others).</p>
