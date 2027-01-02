---
title: "pfsretime(1)"
name: "pfsretime"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsretime/"
description: "pfsretime – Retime an animation stream from one frame-rate to another"
---

<p>pfsretime – Retime an animation stream from one frame-rate to another</p> <h2>SYNOPSIS</h2>
<pre><code>pfsretime [--in-fps &lt;fps&gt; | --out-fps &lt;fps&gt;] [--speedup &lt;factor&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Changes the frame-rate of the animation stream from the input-frame rate to the output frame-rate. Currently this is done by skipping or replicating frames. The command can be useful for creating time-lapse animations with temporal tone-mapping operators.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>in-fps</b> &lt;fps&gt;, -<b>i</b> &lt;fps&gt;</dt> 
<dd>The frame-rate of the input animation stream in frames per second. Fractional numbers are supported. By default, the FPS tag in the stream is used. If the tag cannot be found, 30 frames per second is assumed.</dd> 
<dt>--<b>out-fps</b> &lt;fps&gt;, -<b>o</b> &lt;fps&gt;</dt> 
<dd>The frame-rate of the output animation stream in frames per second. Fractional numbers are supported. The default value is 30 frames per second.</dd> 
<dt>--<b>speedup</b> &lt;factor&gt;, -<b>s</b> &lt;factor&gt;</dt> 
<dd>How much faster (factor &gt; 1) or slower (factor &lt; 1) the output animation should run as compared with the input animation. The output frame-rate is kept the same as the input frame-rate.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin frame%04d.hdr | pfsretime -v -i 1 -o 30 | pfstmo_mantiuk08 | pfsout res/frame%04d.jpg</dt> 

<dd>Read the sequence of animation frames at 1 frame per second and output the sequence at 30 frames per second. This will replicate each input frame 30 times. The frames are then tone-mapped and stored in the res folder.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfstmo_mantiuk08</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
