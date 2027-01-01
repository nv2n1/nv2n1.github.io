---
title: "function::stack(3)"
name: "function-stack"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-stack/"
description: "function::stack – Return address at given depth of kernel stack backtrace"
---

<p>function::stack – Return address at given depth of kernel stack backtrace</p> <h2>SYNOPSIS</h2>
<pre><code>    stack:long(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>number of levels to descend in the stack.</p> <h2>DESCRIPTION</h2>
<p>Performs a simple (kernel) backtrace, and returns the element at the specified position. The results of the backtrace itself are cached, so that the backtrace computation is performed at most once no matter how many times <b>stack</b> is called, or in what order.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
