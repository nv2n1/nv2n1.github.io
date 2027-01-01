---
title: "function::ns_pgrp(3)"
name: "function-ns_pgrp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ns_pgrp/"
description: "function::ns_pgrp – Returns the process group ID of the current process as seen in a pid namespace"
---

<p>function::ns_pgrp – Returns the process group ID of the current process as seen in a pid namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    ns_pgrp:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the process group ID of the current process as seen in the target pid namespace if provided, or the stap process namespace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
