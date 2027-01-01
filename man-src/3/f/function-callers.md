---
title: "function::callers(3)"
name: "function-callers"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-callers/"
description: "function::callers – Return first n elements of kernel stack backtrace"
---

<p>function::callers – Return first n elements of kernel stack backtrace</p> <h2>SYNOPSIS</h2>
<pre><code>    callers:string(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>number of levels to descend in the stack (not counting the top level). If n is -1, print the entire stack.</p> <h2>DESCRIPTION</h2>
<p>This function returns a string of the first n hex addresses from the backtrace of the kernel stack. Output may be truncated as per maximum string length (MAXSTRINGLEN).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-caller</i>(3stap)</p>
