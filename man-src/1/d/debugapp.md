---

title: "debugapp(1)"
name: "debugapp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debugapp/"
description: "debugapp – A wrapper for openapp."
---

<p>debugapp – A wrapper for openapp.</p> <h2>SYNOPSIS</h2>
<pre><code>debugapp [--find] [--gdb=...] application [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p><b>debugapp</b> is a tool that helps you start or find applications by name in debugging mode. It acts as a wrapper around <b>openapp</b> , and calls openapp with the <b>--debug</b> option; we recommend using openapp directly.</p>
<p>By default gdb is used as the debugger, but this can be changed with the <b>--gdb=</b> option or through the <b>GDB</b> environment variable.</p>
<p>The <i>arguments</i> are the arguments passed to the application.</p>
<p>See the <b>openapp</b> (1) man-page for a complete description.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-openapp/">openapp</a>(1)</p> <h2>HISTORY</h2>
<p>Work on <b>debugapp</b> started in October 1997 by Ovidiu Predescu &lt;ovidiu@net-community.com&gt;. In October 2006 Nicola Pero &lt;nicola.pero@meta-innovation.com&gt; merged it with openapp.</p>
 <h2>AUTHORS</h2>
<p>This man page was written by Dennis Leeuw &lt;dleeuw@made-it.com&gt;.</p>
