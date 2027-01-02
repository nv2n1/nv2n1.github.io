---
title: "canplayer(1)"
name: "canplayer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canplayer/"
description: "canplayer – manual page for canplayer 2023.03-1build1"
---

<p>canplayer – manual page for canplayer 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>canplayer &lt;options&gt; [interface assignment]*</code></pre><h2>DESCRIPTION</h2>
<p>canplayer - replay a compact CAN frame logfile to CAN devices.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b> &lt;infile&gt;</dt> 
<dd>(default stdin)</dd> 
<dt><b>-l</b> &lt;num&gt;</dt> 
<dd>(process input file &lt;num&gt; times) (Use 'i' for infinite loop - default: 1)</dd> 
<dt><b>-t</b></dt> 
<dd>(ignore timestamps: send frames immediately)</dd> 
<dt><b>-i</b></dt> 
<dd>(interactive - wait for ENTER key to process next frame)</dd> 
<dt><b>-n</b> &lt;count&gt;</dt> 
<dd>(terminate after processing &lt;count&gt; CAN frames)</dd> 
<dt><b>-g</b> &lt;ms&gt;</dt> 
<dd>(gap in milli seconds - default: 1 ms)</dd> 
<dt><b>-s</b> &lt;s&gt;</dt> 
<dd>(skip gaps in timestamps &gt; 's' seconds)</dd> 
<dt><b>-x</b></dt> 
<dd>(disable local loopback of sent CAN frames)</dd> 
<dt><b>-v</b></dt> 
<dd>(verbose: print sent CAN frames)</dd>
</dl> <h3>Interface assignment:</h3>
<dl> 
 
<dd>0..n assignments like &lt;write-if&gt;=&lt;log-if&gt;</dd>
</dl>
<dl> 
<dt>e.g. vcan2=can0</dt> 
<dd>(send frames received from can0 on vcan2)</dd> 
<dt>extra hook: stdout=can0</dt> 
<dd>(print logfile line marked with can0 on stdout)</dd> 
<dt>No assignments</dt> 
<dd>=&gt; send frames to the interface(s) they had been received from</dd>
</dl>
<p>Lines in the logfile not beginning with '(' (start of timestamp) are ignored.</p>
