---
title: "alevt(1)"
name: "alevt"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alevt/"
description: "alevt – a teletext browser for analogue and DVB channels."
---

<p>alevt – a teletext browser for analogue and DVB channels.</p> <h2>SYNOPSIS</h2>
<pre><code>alevt [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>alevt</b> commands.</p>
<p><b>alevt</b> is a program to read teletext from analogue or DVB channels.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c &lt;channel&gt;</b></dt> 
<dd>channel name (dvb only)</dd> 
<dt><b>-ch -child &lt;ppp.ss&gt;</b></dt> 
<dd>child window</dd> 
<dt><b>-cs -charset &lt;latin-1/2/koi8-r/iso8859-7&gt;</b></dt> 
<dd>character set <b>-doublefont</b>/<b>-df</b> Instructs alevt to use double sized fonts.</dd> 
<dt><b>-h -help</b></dt> 
<dd>print this page</dd> 
<dt><b>-o &lt;outfile&gt;</b></dt> 
<dd>path + file for all services (dvb only)</dd> 
<dt><b>-p -parent &lt;ppp.ss&gt;</b></dt> 
<dd>parent window</dd> 
<dt><b>-s -sid &lt;sid&gt;</b></dt> 
<dd>service id (dvb only)</dd> 
<dt><b>-t -ttpid &lt;ttpid&gt;</b></dt> 
<dd>teletext pid (dvb only)</dd> 
<dt><b>-v -vbi &lt;vbidev&gt;</b></dt> 
<dd>vbi device</dd> 
<dt>Sequence: /dev/vbi; /dev/vbi0; /dev/video0; /dev/dvb/adapter0/demux0</dt> 
 
<dt>Order is important! Each page number opens a new window</dt> 
<dd>with the previously given geometry, device, and display.</dd> 
<dt>ppp.ss stands for a page number and an optional</dt> 
<dd>subpage number (example: 123.4).</dd> 
<dt>The -child option requires a parent window. So it must</dt> 
<dd>be preceded by a parent or another child window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-alevt-cap/">alevt-cap</a></b>(1),<b><a href="/docs/linux/man/1-alevt-date/">alevt-date</a></b>(1).</p> <h2>AUTHOR</h2>
<p>alevt was written by Edgar Toernig &lt;froese@gmx.de&gt;.</p>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
