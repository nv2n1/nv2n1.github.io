---
title: "function::regparm(3)"
name: "function-regparm"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-regparm/"
description: "function::regparm – Specify regparm value used to compile function"
---

<p>function::regparm – Specify regparm value used to compile function</p> <h2>SYNOPSIS</h2>
<pre><code>    regparm(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>original regparm value</p> <h2>DESCRIPTION</h2>
<p>Call this function with argument n before accessing function arguments using the *_arg function is the function was build with the gcc -mregparm=n option.</p>
<p>(The i386 kernel is built with \-mregparm=3, so systemtap considers regparm(3) the default for kernel functions on that architecture.) Only valid on i386 and x86_64 (when probing 32bit applications). Produces an error on other architectures.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
