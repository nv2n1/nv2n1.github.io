---
title: "music(1)"
name: "music"
section: "1"
letter: "m"
url: "/docs/linux/man/1-music/"
description: "music – launch a multi-simulation using MUSIC"
---

<p>music – launch a multi-simulation using MUSIC</p> <h2>SYNOPSIS</h2>
<pre><code>mpirun [mpirun-options] music [options] config
music [options] config...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>music</b> utility.</p>
<p><b>music</b> is used to launch a multi-simulation, i.e., an MPI job partitioned between a set of parallel programs. Such programs need to be MUSIC-aware (see documentation for the MUSIC library). MUSIC also provides facilities for these programs to exchange data.</p>
<p>The second form of the command above (without <b>mpirun</b>) can be used to print out an application rank map or version information.</p> <h2>OPTIONS</h2>
<p>The <b>music</b> utility follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the MUSIC manual.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-m, --map</b></dt> 
<dd>Print application rank map.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>AUTHOR</h2>
<p>MUSIC was written by Mikael Djurfeldt and Örjan Ekeberg for INCF.</p>
<p>This manual page was written by Mikael Djurfeldt &lt;mdj@debian.org&gt;, for the Debian project (but may be used by others).</p>
