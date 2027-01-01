---
title: "function::ucallers(3)"
name: "function-ucallers"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ucallers/"
description: "function::ucallers – Return first n elements of user stack backtrace"
---

<p>function::ucallers – Return first n elements of user stack backtrace</p> <h2>SYNOPSIS</h2>
<pre><code>    ucallers:string(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>number of levels to descend in the stack (not counting the top level). If n is -1, print the entire stack.</p> <h2>DESCRIPTION</h2>
<p>This function returns a string of the first n hex addresses from the backtrace of the user stack. Output may be truncated as per maximum string length (MAXSTRINGLEN).</p> <h2>NOTE</h2>
<p>To get (full) backtraces for user space applications and shared shared libraries not mentioned in the current script run stap with -d /path/to/exe-or-so and/or add --ldd to load all needed unwind data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext</i>(3stap)</p>
