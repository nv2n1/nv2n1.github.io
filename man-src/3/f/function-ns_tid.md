---
title: "function::ns_tid(3)"
name: "function-ns_tid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ns_tid/"
description: "function::ns_tid – Returns the thread ID of a target process as seen in a pid namespace"
---

<p>function::ns_tid – Returns the thread ID of a target process as seen in a pid namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    ns_tid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the thread ID of a target process as seen in the target pid namespace if provided, or the stap process namespace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
