---
title: "xracer-mkmeshnotex(1)"
name: "xracer-mkmeshnotex"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xracer-mkmeshnotex/"
description: "xracer-mkmeshnotex – XRacer texture coordinates maker"
---

<p>xracer-mkmeshnotex – XRacer texture coordinates maker</p> <h2>SYNOPSIS</h2>
<pre><code>xracer-mkmeshnotex [--outputc OUTPUTFILE] --texture TEXTURE [--texscale TEXSCALE] [--rottexture ROTATION] [--cprefix CPREFIX] [--verbose] [INPUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xracer-mkmeshnotex</b> command.</p>

<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<p><b>xracer-mkmeshnotex</b> is a perl script that exports meshes with texture coordinates to Blender. This script takes a simple VideoScape-format mesh file INPUTFILE, adds textures coordinates TEXTURE to it using a very simple algorithm, and generates C source file OUTPUTFILE that contains code suitable to be a scenery object to your track in the game XRacer.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--outputc </b><i>OUTPUTFILE</i><i> </i></dt> 
<dd>the C file to write</dd> 
<dt><b>--texture </b><i>TEXTURE</i><i> </i></dt> 
<dd>the texture to use</dd> 
<dt><b>--texscale </b><i>TEXSCALE</i><i> </i></dt> 
<dd>the texture scale factor (default: 1.0)</dd> 
<dt><b>--rottexture </b><i>ROTATION</i><i> </i></dt> 
<dd>the amount to rotate the texture (in degrees - currently only 0, 90, 180, 270 are supported)</dd> 
<dt><b>--cprefix </b><i>CPREFIX</i><i> </i></dt> 
<dd>the name to use before all C identifiers</dd> 
<dt><b>--verbose</b> </dt> 
<dd>verbose output</dd>
</dl> <h2>SEE ALSO</h2>
<p>xracer (6), XRacer::BVRML (3pm)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ying-Chun Liu (PaulLiu) &lt;grandpaul@gmail.com&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
