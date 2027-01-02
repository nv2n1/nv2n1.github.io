---
title: "osdsh(1)"
name: "osdsh"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osdsh/"
description: "osdsh – Overlays your screen with various system informations"
---

<p>osdsh – Overlays your screen with various system informations</p> <h2>SYNOPSIS</h2>
<pre><code>osdsh [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>osdsh</b> is a a little program that overlays system information using the XOSD library. OSDsh was originally based on osdd but got some features added, like: <br/> * It is able to display a clock. <br/> * Shows the volume levels of the soundcard whenever they change. <br/> * Tells you if you are on- or off-line, and the time you were connected. <br/> * Shows the battery status and <br/> * shows any message you want it to. <br/> <b>osdsh</b> forks to the background when started and should be started in the user's session scripts (like ~/.xsession)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-m mixer</b></dt> 
<dd>Set mixer device. <small>(Default: /dev/mixer)</small></dd> 
<dt><b>-f font</b></dt> 
<dd>Set font <small>(Default: -*-lucidatypewriter-bold-*-*-*-*-240-*-*-*-*-*-*)</small></dd> 
<dt><b>-c color</b></dt> 
<dd>Set color <small>(Default: green)</small></dd> 
<dt><b>-d int</b></dt> 
<dd>Set OSD delay <small>(Default: 5)</small></dd> 
<dt><b>-o int</b></dt> 
<dd>Set shadow offset <small>(Default: 1)</small></dd> 
<dt><b>-p &lt;0|1&gt;</b></dt> 
<dd>Position of the osd: 0 for top, 1 for bottom. <small>(Default: 1 (bottom))</small></dd> 
<dt><b>-a &lt;0|1|2&gt;</b></dt> 
<dd>align of the osd: left, center or right</dd> 
<dt><b>-n number</b></dt> 
<dd>set the nice number so osdsh won't eat your cpu  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>osdctl</b>(1), <b>osdshconfig</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joachim Breitner &lt;nomeata@debian.org&gt;, for the Debian project (but may be used by others).</p>
