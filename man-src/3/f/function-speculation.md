---
title: "function::speculation(3)"
name: "function-speculation"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-speculation/"
description: "function::speculation – Allocate a new id for speculative output"
---

<p>function::speculation – Allocate a new id for speculative output</p> <h2>SYNOPSIS</h2>
<pre><code>    speculation:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>The <b>speculation</b> function is called when a new speculation buffer is needed. It returns an id for the speculative output. There can be multiple threads being speculated on concurrently. This id is used by other speculation functions to keep the threads separate.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::speculative</i>(3stap)</p>
