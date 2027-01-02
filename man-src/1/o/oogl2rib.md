---
title: "oogl2rib(1)"
name: "oogl2rib"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oogl2rib/"
description: "oogl2rib – convert OOGL file to RenderMan rib format"
---

<p>oogl2rib – convert OOGL file to RenderMan rib format</p> <h2>SYNOPSIS</h2>
<pre><code>oogl2rib [-n name] [-B r,g,b] [-w width] [-h height] [-fgb] [infile] [outfile]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>oogl2rib</b> command.</p>
<p><b>oogl2rib</b> Convert OOGL file to RenderMan rib format. Default: read from stdin, write to stdout. Accepts &quot;-&quot; as infile/outfile.</p> <h2>OPTIONS</h2>
<p>The default action is to create a complete rib file containing default camera, lights, etc.</p>
<dl> 
<dt><b>-n</b><i> name</i></dt> 
<dd>Set name for rendered TIFF file (default &quot;geom.tiff&quot;) or framebuffer window (default &quot;geom.rib&quot;).</dd> 
<dt><b>-B</b><i> r,g,b</i></dt> 
<dd>Set background color, each component ranges from 0 to 1. Default is no background.</dd> 
<dt><b>-w</b><i> width</i></dt> 
<dd>Set width of rendered frame, in pixels.</dd> 
<dt><b>-h</b><i> height</i></dt> 
<dd>Set height of rendered frame, in pixels.</dd> 
<dt><b>-f</b></dt> 
<dd>The .rib file renders to on-screen framebuffer instead of TIFF file.</dd> 
<dt><b>-g</b></dt> 
<dd>Output geometry only, no world, no world block.</dd> 
<dt><b>-b</b></dt> 
<dd>Encapsulate geometry-only into a world block. This is the configuration to define a RIB file 'clip object' via the Quick RenderMan specification. Ignores -nBwhf.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>geomview</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Steve Robbins &lt;steven.robbins@videotron.ca&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
