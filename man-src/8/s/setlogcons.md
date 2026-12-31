---
title: "setlogcons(8)"
name: "setlogcons"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setlogcons/"
description: "setlogcons – Send kernel messages to console N"
---

<p>setlogcons – Send kernel messages to console N</p> <h2>SYNOPSIS</h2>
<pre><code>setlogcons [options] [N]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>setlogcons</b> <i>N</i> sets all kernel messages to the console specified as N.</p>
<p>By default kernel messages are sent to the current console.</p>
<p>To change the level of messages sent, use <b>dmesg</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>setlogcons</b> was originally written by Andries Brouwer for the kbd package.</p>
<p>This manual page was written by Alastair McKinstry.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1)</p>
