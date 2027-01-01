---
title: "function::ns_egid(3)"
name: "function-ns_egid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ns_egid/"
description: "function::ns_egid – Returns the effective gid of a target process as seen in a user namespace"
---

<p>function::ns_egid – Returns the effective gid of a target process as seen in a user namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    ns_egid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the effective gid of a target process as seen in the target user namespace if provided, or the stap process namespace</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
