---
title: "function::sid(3)"
name: "function-sid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sid/"
description: "function::sid – Returns the session ID of the current process"
---

<p>function::sid – Returns the session ID of the current process</p> <h2>SYNOPSIS</h2>
<pre><code>    sid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>The session ID of a process is the process group ID of the session leader. Session ID is stored in the signal_struct since Kernel 2.6.0.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
