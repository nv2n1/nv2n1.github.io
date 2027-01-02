---
title: "VRMLConverter(1)"
name: "vrmlconverter"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vrmlconverter/"
description: "VRMLConverter – converts VRML to OGRE .mesh files"
---

<p>VRMLConverter – converts VRML to OGRE .mesh files</p> <h2>SYNOPSIS</h2>
<pre><code>VRMLConverter sourcefile [destfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>VRMLConverter</b> converts VRML97 files to .mesh files containing static meshes and materials.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>

<dl> 
<dt><b>sourcefile</b></dt> 
<dd>Name of the VRML97 file to convert  </dd> 
<dt><b>destfile</b></dt> 
<dd>Optional name of file to write to. If you don't specify this OGRE overwrites the existing file.  </dd>
</dl> <h2>NOTES</h2>
<p>Make sure your objects are tesselated. They don't have to be triangulated - the converter takes care of that, but primitive shapes (like spheres, boxes, etc) are not recognised.</p>
<p>If you want the mesh to contain normals (which is usually the case), then make sure that normals are exported. There is usually an option for this in the modeler, but the default is 'off' in most programs.</p>
 <h2>AUTHOR</h2>
<p>This manual page was compiled by Simon Schmeisser &lt;s.schmeisser@gmx.net&gt; based on a README.txt in the source directory for the Debian GNU/Linux system, but may be used by others.</p>
