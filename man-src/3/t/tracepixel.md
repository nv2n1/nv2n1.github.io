---
title: "TracePixel(3)"
name: "tracepixel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracepixel/"
description: "vpTracePixel – print a trace of the voxels composited into a pixel"
---

<p>vpTracePixel – print a trace of the voxels composited into a pixel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpTracePixel(vpc, trace_u, trace_v)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>trace_u, trace_v;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>trace_u, trace_v</i></dt> 
<dd>Intermediate image coordinates of the pixel to trace.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This routine is for debugging the rendering algorithms. If <i>(trace_u, trace_v)</i> is a valid set of coordinates in the intermediate image then a printout appears during rendering showing a trace of all of the voxels that contribute to the pixel. The intermediate image is not the same as the final image; see vpGetvpSetImage(3).</p>
<p>The VolPack library must be compiled with the -DDEBUG compiler option for this function to have any effect.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3)</p>
