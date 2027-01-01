---
title: "function::ns_ppid(3)"
name: "function-ns_ppid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ns_ppid/"
description: "function::ns_ppid – Returns the process ID of a target process's parent process as seen in a pid namespace"
---

<p>function::ns_ppid – Returns the process ID of a target process's parent process as seen in a pid namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    ns_ppid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function return the process ID of the target proccess's parent process as seen in the target pid namespace if provided, or the stap process namespace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
