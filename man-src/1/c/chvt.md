---

title: "chvt(1)"
name: "chvt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chvt/"
description: "chvt – change foreground virtual terminal"
---

<p>chvt – change foreground virtual terminal</p> <h2>SYNOPSIS</h2>
<pre><code>chvt [option...] [N]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>chvt</b> <i>N</i> makes <i>/dev/ttyN</i> the foreground terminal. (The corresponding screen is created if it did not exist yet. To get rid of unused VTs, use <b><a href="/docs/linux/man/1-deallocvt/">deallocvt</a></b>(1).) The key combination (Ctrl-)LeftAlt-F<i>N</i> (with <i>N</i> in the range 1-12) usually has a similar effect.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-deallocvt/">deallocvt</a></b>(1), <b><a href="/docs/linux/man/1-openvt/">openvt</a></b>(1)</p>
