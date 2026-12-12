---

title: "jstest(1)"
name: "jstest"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jstest/"
description: "jstest – joystick test program"
---

<p> jstest &#8211; joystick test program</p>
<h2>SYNOPSIS</h2>
<p> <code>jstest</code> [<code>--normal</code>] [<code>--old</code>] [<code>--event</code>] [<code>--nonblock</code>] [<code>--select</code>] &lt;<i>device-name</i>&gt;</p>
<h2>DESCRIPTION</h2>
<p> <code>jstest</code> can be used to test all the features of the Linux joystick API, including non-blocking and <code><a href="/docs/linux/man/2-select/">select</a></code>(2) access, as well as version 0.x compatibility mode. </p>
<p> It is also intended to serve as an example implementation for those who wish to learn how to write their own joystick using applications.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--normal</code></dt>
<dd> One-line mode showing immediate status.</dd>
<dt><code>--old</code></dt>
<dd> Same as &#8211;normal, using 0.x interface.</dd>
<dt><code>--event</code></dt>
<dd> Prints events as they come in.</dd>
<dt><code>--nonblock</code></dt>
<dd> Same as &#8211;event, in nonblocking mode.</dd>
<dt><code>--select</code></dt>
<dd> Same as &#8211;event, using <code><a href="/docs/linux/man/2-select/">select</a></code>(2) call.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-fftest/">fftest</a></code>(1), <code><a href="/docs/linux/man/1-jscal/">jscal</a></code>(1).</p>
<h2>AUTHOR</h2>
<p> <code>jstest</code> was written by Vojtech Pavlik. </p>
<p> This manual page was written by Stephen Kitt &lt;steve [at] sk2.org&gt;, for the Debian GNU/Linux system (but may be used by others). </p>
