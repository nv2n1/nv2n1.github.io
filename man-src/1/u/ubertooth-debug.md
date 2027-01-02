---
title: "ubertooth-debug(1)"
name: "ubertooth-debug"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-debug/"
description: "ubertooth-debug – Classic Bluetooth discovery, sniffing, and decoding"
---

<p>ubertooth-debug – Classic Bluetooth discovery, sniffing, and decoding</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-debug -r &lt;number&gt;[,&lt;number&gt;[,...]]</code></pre><h2>DESCRIPTION</h2>
<p>ubertooth-debug(1) is a tool for reading register values from the CC2400 chip on Ubertooth One. It is primarily designed to assist firmware development but may be of interest to curious hackers.</p>
 <h2>OPTIONS</h2>
<p>Options:</p>
<ul> <li><b>-r &lt;reg&gt;[,&lt;reg&gt; [,[...]]]</b> : Read one or more registers from the CC2400 on Ubertooth</li> <li><b>-r &lt;start&gt;-&lt;end&gt;</b> : Read a consecutive set of registers from the CC2400 on Ubertooth</li> <li><b>-v &lt;0-2&gt;</b> : Sets the level of verbosity, default is 1.</li> <li><b>-U&lt;0-7&gt;</b> : Which Ubertooth device to use  </li>
</ul> <h2>EXAMPLES</h2>
<p>To read the MANOR register, use:</p>

 
<pre>ubertooth-debug -r 19
</pre> 
<p>Registers can also be specified by name, the following will also read the MANOR register:</p>

 
<pre>ubertooth-debug -r %manor
</pre> 
<p>Read a range of registers:</p>

 
<pre>ubertooth-debug -r 19-22
</pre> 
<p>Dump all registers with:</p>

 
<pre>ubertooth-debug -r 0x00-0x70
</pre>  <h2>SEE ALSO</h2>
<p>ubertooth(7): overview of Project Ubertooth</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Dominic Spill.</p>
 <h2>COPYRIGHT</h2>
<p>ubertooth-debug(1) is Copyright (c) 2010-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
