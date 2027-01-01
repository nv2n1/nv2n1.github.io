---
title: "dib3000-watch(1)"
name: "dib3000-watch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dib3000-watch/"
description: "dib3000-watch – a program to check DVB cards."
---

<p>dib3000-watch – a program to check DVB cards.</p> <h2>SYNOPSIS</h2>
<pre><code>dib3000-watch [options]&lt;channelname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dib3000-watch</b> commands.</p>
<p><b>dib3000-watch</b> is a program to check DVB cards.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d &lt;i2c-device&gt;</b></dt> 
<dd>-d: normally one of /dev/i2c-[0-255]</dd> 
<dt><b>-a &lt;i2c-address&gt;</b></dt> 
<dd>-a: is 8 for DiB3000M-B and 9, 10, 11 or 12 for DiB3000M-C or DiB3000-P</dd> 
<dt><b>-o &lt;type&gt;</b></dt> 
<dd>-o: output type (print|csv) (default: print)</dd> 
<dt><b>-i &lt;seconds&gt;</b></dt> 
<dd>-i: query interval in seconds (default: 0.1)</dd> 
<dt><b>-h</b></dt> 
<dd>print this help text</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2005 by Patrick Boettcher &lt;patrick.boettcher@desy.de&gt;</p>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
