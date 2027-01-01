---
title: "function::ubacktrace(3)"
name: "function-ubacktrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ubacktrace/"
description: "function::ubacktrace – Hex backtrace of current user-space task stack."
---

<p>function::ubacktrace – Hex backtrace of current user-space task stack.</p> <h2>SYNOPSIS</h2>
<pre><code>    ubacktrace:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Return a string of hex addresses that are a backtrace of the stack of the current task. Output may be truncated as per maximum string length. Returns empty string when current probe point cannot determine user backtrace. See <b>backtrace</b> for kernel traceback.</p> <h2>NOTE</h2>
<p>To get (full) backtraces for user space applications and shared shared libraries not mentioned in the current script run stap with -d /path/to/exe-or-so and/or add --ldd to load all needed unwind data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-unwind</i>(3stap)</p>
