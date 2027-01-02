---
title: "calceph_inspector(1)"
name: "calceph_inspector"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calceph_inspector/"
description: "calceph_inspector – displays a summary of the contents and time coverage for an ephemeris file"
---

<p>calceph_inspector – displays a summary of the contents and time coverage for an ephemeris file</p> <h2>SYNOPSIS</h2>
<pre><code>calceph_inspector [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>calceph_inspector</b> displays a summary of the contents of the file to the standard output.</p>
<p>For each segment, it displays its time coverage, the target body, the center body and the data representation. If the file provides some constants, the name and the associated value of each constant are displayed.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>calceph_inspector examples/example1.bsp</b></dt> 
<dd>List the contents of the ephemeris file examples/example1.bsp</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Mickael Gastineau (Mickael.Gastineau@obspm.fr)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2024 CNRS, Observatoire de Paris, Observatoire de la Côte d'Azur</p>
