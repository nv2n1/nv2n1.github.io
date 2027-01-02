---
title: "kv4lsetup(1)"
name: "kv4lsetup"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kv4lsetup/"
description: "k4vlsetup – setup grabbing card"
---

<p>k4vlsetup – setup grabbing card</p> <h2>SYNOPSIS</h2>
<pre><code>k4vlsetup [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>k4vlsetup</b></p>
<p>kv4lsetup must either be called as root or run setuid root</p>
<p>if kv4lsetup doesn't run as root, it cannot set the address of the framebuffer correctly, so avicap will crash - it might even crash your computer</p>
<p>kv4lsetup will be started automatically by avicap</p>
 <h2>OPTIONS</h2>
<p><b>-h --help</b> Show help message</p>
<dl> 
<dt><b>-t=&lt;number&gt; --verbose=&lt;number&gt;</b></dt> 
<dd>be verbose use 0 for no verbosity, <br/> 1 for normal and 2 for more verboseness</dd> 
<dt><b>-l --device &lt;v4l-device&gt;</b></dt> 
<dd>sets your v4l device (usually /dev/video)</dd> 
 

</dl> <h2>SEE ALSO</h2>
<p><b>avicap(1)</b></p>
