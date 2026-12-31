---

title: "jstest(1)"
name: "jstest"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jstest/"
description: "jstest – joystick test program"
---

<p>jstest – joystick test program</p> <h2>SYNOPSIS</h2>
<pre><code>jstest [--normal] [--old] [--event] [--nonblock] [--select] &lt;device-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>jstest</b> can be used to test all the features of the Linux joystick API, including non-blocking and <b><a href="/docs/linux/man/2-select/">select</a></b>(2) access, as well as version 0.x compatibility mode.</p>
<p>It is also intended to serve as an example implementation for those who wish to learn how to write their own joystick using applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--normal</b></dt> 
<dd>One-line mode showing immediate status.</dd> 
<dt><b>--old</b></dt> 
<dd>Same as --normal, using 0.x interface.</dd> 
<dt><b>--event</b></dt> 
<dd>Prints events as they come in.</dd> 
<dt><b>--nonblock</b></dt> 
<dd>Same as --event, in nonblocking mode.</dd> 
<dt><b>--select</b></dt> 
<dd>Same as --event, using <b><a href="/docs/linux/man/2-select/">select</a></b>(2) call.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fftest/">fftest</a></b>(1), <b><a href="/docs/linux/man/1-jscal/">jscal</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>jstest</b> was written by Vojtech Pavlik.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
