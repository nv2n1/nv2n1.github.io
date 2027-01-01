---
title: "function::target_set_pid(3)"
name: "function-target_set_pid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-target_set_pid/"
description: "function::target_set_pid – Does pid descend from target process?"
---

<p>function::target_set_pid – Does pid descend from target process?</p> <h2>SYNOPSIS</h2>
<pre><code>    target_set_pid(pid:)</code></pre><h2>ARGUMENTS</h2>
<p><i>pid</i></p>
<p>The pid of the process to query</p> <h2>DESCRIPTION</h2>
<p>This function returns whether the given process-id is within the “target set”, that is whether it is a descendant of the top-level <b>target</b> process.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::target_set</i>(3stap)</p>
