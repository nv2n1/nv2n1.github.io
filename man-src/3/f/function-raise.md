---
title: "function::raise(3)"
name: "function-raise"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-raise/"
description: "function::raise – raise a signal in the current thread"
---

<p>function::raise – raise a signal in the current thread</p> <h2>SYNOPSIS</h2>
<pre><code>    raise(signo:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>signo</i></p>
<p>signal number</p> <h2>DESCRIPTION</h2>
<p>This function calls the kernel send_sig routine on the current thread, with the given raw unchecked signal number. It may raise an error if <b>send_sig</b> failed. It requires guru mode.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::guru-signal</i>(3stap)</p>
