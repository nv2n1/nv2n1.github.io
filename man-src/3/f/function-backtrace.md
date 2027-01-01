---
title: "function::backtrace(3)"
name: "function-backtrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-backtrace/"
description: "function::backtrace – Hex backtrace of current kernel stack"
---

<p>function::backtrace – Hex backtrace of current kernel stack</p> <h2>SYNOPSIS</h2>
<pre><code>    backtrace:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns a string of hex addresses that are a backtrace of the kernel stack. Output may be truncated as per maximum string length (MAXSTRINGLEN). See <b>ubacktrace</b> for user-space backtrace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-unwind</i>(3stap)</p>
