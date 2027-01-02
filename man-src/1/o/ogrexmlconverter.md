---
title: "OgreXMLConverter(1)"
name: "ogrexmlconverter"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogrexmlconverter/"
description: "OgreXMLConverter – converts data between XML and Ogre binary formats"
---

<p>OgreXMLConverter – converts data between XML and Ogre binary formats</p> <h2>SYNOPSIS</h2>
<pre><code>OgreXMLConverter [-i] [-e] [-l lodlevels] [-d loddist] [[-p lodpercent][-f lodnumtris]] sourcefile [destfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>OgreXMLConverter</b> converts data between XML and Ogre binary formats.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Interactive mode - prompt for options  </dd> 
<dt><b>-e</b></dt> 
<dd>DON'T generate edge lists (for stencil shadows)  </dd> 
<dt><b>-r</b></dt> 
<dd>DON'T reorganise vertex buffers to OGRE recommended format  </dd> 
<dt><b>-t</b></dt> 
<dd>Generate tangents (for normal mapping)  </dd> 
<dt>The following options are only applicable when converting XML to Mesh:</dt> 
 
<dt><b>-l lodlevels</b></dt> 
<dd>Number of LOD levels  </dd> 
<dt><b>-d loddist</b></dt> 
<dd>Distance increment to reduce LOD  </dd> 
<dt><b>-p lodpercent</b></dt> 
<dd>Percentage triangle reduction amount per LOD  </dd> 
<dt><b>-f lodnumtris</b></dt> 
<dd>Fixed vertex reduction per LOD  </dd> 
<dt><b>sourcefile</b></dt> 
<dd>Name of the file to convert  </dd> 
<dt><b>destfile</b></dt> 
<dd>Optional name of file to write to. If you don't specify this OGRE works it out through the extension and the XML contents if the source is XML. For example test.mesh becomes test.xml, test.xml becomes test.mesh if the XML document root is &lt;mesh&gt; etc.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Moritz Muehlenhoff &lt;jmm@inutil.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
