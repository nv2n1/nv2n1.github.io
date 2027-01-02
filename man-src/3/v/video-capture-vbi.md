---
title: "Video::Capture::VBI(3)"
name: "video-capture-vbi"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-capture-vbi/"
description: "Video::Capture::VBI – Functions to manipulate vbi fields & lines."
---

<p>Video::Capture::VBI – Functions to manipulate vbi fields &amp; lines.</p> <h2>SYNOPSIS</h2>
<pre><code>   use Video::Capture::VBI;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>new</dt> 
<dd>Create a new VBI decoder object. VBI decoding often requires state, which this object represents</dd> 
<dt>reset (NYI)</dt> 
<dd>Reset the state (e.g. after switching a channel).</dd>
</dl> <h2>CONSTANTS / MASK OPERATORS</h2>
<p>The following constants are available (see ETS 300 706 for a more thorough definition).</p>

<pre>   VTX_SUB 0x003f7f # S1..S4 field mask
   VTX_C4  0x000080 # erase page
   VTX_C5  0x004000 # newsflash
   VTX_C6  0x008000 # subtitle
   VTX_C7  0x010000 # suppress header
   VTX_C8  0x020000 # update indicator
   VTX_C9  0x040000 # interrupted sequence
   VTX_C10 0x080000 # inhibit display
   VTX_C11 0x100000 # magazine serial
   VTX_C12 0x200000 # ... option ...
   VTX_C13 0x400000 # ... character ...
   VTX_C14 0x800000 # ... set
</pre>
<p>The following mask functions all take a single &quot;CTRL&quot; bitfield and return the corresponding subfield:</p>

<pre>   VTX_S1  (shift    )&amp;15 } # S1
   VTX_S2  (shift&gt;&gt; 4)&amp; 7 } # S2
   VTX_S3  (shift&gt;&gt; 8)&amp;15 } # S3
   VTX_S4  (shift&gt;&gt;12)&amp; 3 } # S4
   VTX_NOC (shift&gt;&gt;21)&amp; 7 } # national character set...
</pre>
