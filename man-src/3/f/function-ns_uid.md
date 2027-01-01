---
title: "function::ns_uid(3)"
name: "function-ns_uid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ns_uid/"
description: "function::ns_uid – Returns the user ID of a target process as seen in a user namespace"
---

<p>function::ns_uid – Returns the user ID of a target process as seen in a user namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    ns_uid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the user ID of the target process as seen in the target user namespace if provided, or the stap process namespace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
