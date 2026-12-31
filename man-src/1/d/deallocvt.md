---

title: "deallocvt(1)"
name: "deallocvt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deallocvt/"
description: "deallocvt – deallocate unused virtual consoles"
---

<p>deallocvt – deallocate unused virtual consoles</p> <h2>SYNOPSIS</h2>
<pre><code>deallocvt [option...] [N ...]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>deallocvt</b> deallocates kernel memory and data structures for all unused virtual consoles. If one or more arguments <i>N</i> ... are given, only the corresponding consoles <i>/dev/ttyN</i> are deallocated.</p>
<p>A virtual console is unused if it is not the foreground console, and no process has it open for reading or writing, and no text has been selected on its screen.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chvt/">chvt</a></b>(1), <b><a href="/docs/linux/man/1-openvt/">openvt</a></b>(1)</p>
