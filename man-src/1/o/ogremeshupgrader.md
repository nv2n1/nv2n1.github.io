---
title: "OgreMeshUpgrader(1)"
name: "ogremeshupgrader"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogremeshupgrader/"
description: "OgreMeshUpgrade – upgrades .mesh files to the latest version"
---

<p>OgreMeshUpgrade – upgrades .mesh files to the latest version</p> <h2>SYNOPSIS</h2>
<pre><code>OgreMeshUpgrade [-e] [-t] sourcefile [destfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>OgreMeshUpgrade</b> upgrades an Ogre .mesh definition to the latest version.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-e</b></dt> 
<dd>DON'T generate edge lists (for stencil shadows)  </dd> 
<dt><b>-t</b></dt> 
<dd>Generate tangents (for normal mapping)  </dd> 
<dt><b>sourcefile</b></dt> 
<dd>Name of the file to convert  </dd> 
<dt><b>destfile</b></dt> 
<dd>Optional name of file to write to. If you don't specify this OGRE overwrites the existing file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Moritz Muehlenhoff &lt;jmm@inutil.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
