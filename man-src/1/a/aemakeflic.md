---
title: "aemakeflic(1)"
name: "aemakeflic"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aemakeflic/"
description: "aemakeflic – produce an animation from an aewan document"
---

<p>aemakeflic – produce an animation from an aewan document</p> <h2>SYNOPSIS</h2>
<pre><code>aemakeflic [-f {less|sh}] [-N] [-b] [-d &lt;delay&gt;] input.ae [outputfile.ext]</code></pre><h2>DESCRIPTION</h2>
<p>This utility will make an ascii animation out of an aewan document. It can currently produce animations in two formats: a shellscript which, when executed, will display the animation and a &quot;less movie&quot; intended to be &quot;played&quot; on the very popular 'less' output pager -- that is, the user will see the animation as he pages down through the file in an appropriate window size.</p>
<p>Each layer in the aewan document is interpreted as one frame of the animation. Layer transparency and compositing are not used: each layer becomes a frame.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>specifies output format - can &quot;sh&quot; for a shellscript or &quot;less&quot; for a &quot;less movie&quot;</dd> 
<dt><b>-N</b></dt> 
<dd>omit the initial instructions that are normally included in the resulting file. The instructions will orient the user as to how to play the file.</dd> 
<dt><b>-b</b></dt> 
<dd>disables output of color (only characters will be printed).</dd> 
<dt><b>-d delay</b></dt> 
<dd>specifies the delay between frames (for shellscript only), given in milliseconds.  </dd>
</dl> <h2>AUTHORS</h2>
<p>This program is part of the Aewan Ascii Art Editor package. See aewan(1) for author information.</p>
 <h2>LICENSE</h2>
<p>Copyright (c) 2004-2005 Bruno Takahashi C. de Oliveira. All rights reserved.</p>
<p>This program is licensed under the GNU General Public License, version 2 or, at your option, any later version. For full license information, please refer to the COPYING file that accompanies the program.</p>
 <h2>SEE ALSO</h2>
<p><b>aewan</b>(1), <b>aewan</b>(5), <b>aecat</b>(1)</p>
