---

title: "irsimreceive(1)"
name: "irsimreceive"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irsimreceive/"
description: "irsimreceive – Decode IR durations data."
---

<p><b>irsimreceive</b> - Decode IR durations data.</p> <h2>SYNOPSIS</h2>
<pre><code>irsimreceive [options] &lt;configfile&gt; &lt;datafile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple test tool which decodes duration data in <i>datafile</i> using an lircd.conf type <i>configfile</i>. The outputted data is in the same format as on the lircd output socket.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-U, --plugindir &lt;<i>dir</i>&gt;</b></dt> 
<dd>Load drivers from &lt;<i>dir</i>&gt;.  </dd> 
<dt><b>-v , --version</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>-h , --help</b></dt> 
<dd>Print help message.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.cache/irsimreceive.log</b></dt> 
<dd>Debug log. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/irsimreceive.log. The amount of logging respects the LIRC_LOGLEVEL environment variable, defaulting to the debug value in the [lircd] section of lirc_options.conf.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
