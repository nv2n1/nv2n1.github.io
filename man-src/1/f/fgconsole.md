---

title: "fgconsole(1)"
name: "fgconsole"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fgconsole/"
description: "fgconsole – print the number of the active VT."
---

<p>fgconsole – print the number of the active VT.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fgconsole [options]</code></pre><h2>DESCRIPTION</h2>
<p>If the active Virtual Terminal is <i>/dev/ttyN</i>, then prints <i>N</i> on standard output.</p>
<p>If the console is a serial console, then &quot;serial&quot; is printed instead.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--next-available</b></dt> 
<dd>Will show the next unallocated virtual terminal. Normally 6 virtual terminals are allocated, with number 7 used for X; this will return &quot;8&quot; in this case.</dd> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.  </dd>
</dl> <h2>NOTES</h2>
<p>Under <i>devfs</i>, the consoles are in <i>/dev/vc/N</i>. <i>devfsd</i> may maintain symlinks for compatibility.</p> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt; <br/> Manpage by Alastair McKinstry &lt;mckinstry@computer.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chvt/">chvt</a></b>(1), <b><a href="/docs/linux/man/1-deallocvt/">deallocvt</a></b>(1), <b><a href="/docs/linux/man/1-openvt/">openvt</a></b>(1)</p>
