---
title: "function::probefunc(3)"
name: "function-probefunc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-probefunc/"
description: "function::probefunc – Return the probe point's function name, if known"
---

<p>function::probefunc – Return the probe point's function name, if known</p> <h2>SYNOPSIS</h2>
<pre><code>    probefunc:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the name of the function being probed based on the current address, as computed by symname(<b>addr</b>) or usymname(<b>uaddr</b>) depending on probe context (whether the probe is a user probe or a kernel probe).</p> <h2>PLEASE NOTE</h2>
<p>this function's behaviour differs between SystemTap 2.0 and earlier versions. Prior to 2.0, <b>probefunc</b> obtained the function name from the probe point string as returned by <b>pp</b>, and used the current address as a fallback.</p>
<p>Consider using <b>ppfunc</b> instead.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
