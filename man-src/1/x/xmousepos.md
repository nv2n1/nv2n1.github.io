---
title: "xmousepos(1)"
name: "xmousepos"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmousepos/"
description: "xmousepos – Gets and prints the current mouse position"
---

<p>xmousepos – Gets and prints the current mouse position</p> <h2>SYNOPSIS</h2>
<pre><code>xmousepos [windowid]</code></pre><h2>DESCRIPTION</h2>
<p><b>xmousepos</b> is a program that gets and prints the current mouse position in the window specified by <i>windowid</i> or from the current window by default. The output has the form <i>X Y U V</i> where</p>
<dl> 
<dt><i>X</i></dt> 
<dd>- root x position</dd> 
<dt><i>Y</i></dt> 
<dd>- root y position</dd> 
<dt><i>U</i></dt> 
<dd>- mouse relative x position to the window.</dd> 
<dt><i>V</i></dt> 
<dd>- mouse relative y position to the window.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pat2ppm</b>(1), <b>patextract</b>(1), <b>png2pat</b>(1), <b>rgb2pat</b>(1), <b>visgrep</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>xmousepos</b> was written by Steve Slaven &lt;bpk@hoopajoo.net&gt;.</p>
<p>This manual page was written by Kapil Hari Paranjape &lt;kapil@debian.org&gt;, for the Debian project (but may be used by others).</p>
