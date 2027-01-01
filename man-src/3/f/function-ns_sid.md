---
title: "function::ns_sid(3)"
name: "function-ns_sid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ns_sid/"
description: "function::ns_sid – Returns the session ID of the current process as seen in a pid namespace"
---

<p>function::ns_sid – Returns the session ID of the current process as seen in a pid namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    ns_sid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>The namespace-aware session ID of a process is the process group ID of the session leader as seen in the target pid namespace if provided, or the stap process namespace. Session ID is stored in the signal_struct since Kernel 2.6.0.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
