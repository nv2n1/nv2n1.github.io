---
title: "function::sprint_ubacktrace(3)"
name: "function-sprint_ubacktrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sprint_ubacktrace/"
description: "function::sprint_ubacktrace – Return stack back trace for current user-space task as string."
---

<p>function::sprint_ubacktrace – Return stack back trace for current user-space task as string.</p> <h2>SYNOPSIS</h2>
<pre><code>    sprint_ubacktrace:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Returns a simple backtrace for the current task. One line per address. Includes the symbol name (or hex address if symbol couldn't be resolved) and module name (if found). Includes the offset from the start of the function if found, otherwise the offset will be added to the module (if found, between brackets). Returns the backtrace as string (each line terminated by a newline character). Note that the returned stack will be truncated to MAXSTRINGLEN, to print fuller and richer stacks use <b>print_ubacktrace</b>. Equivalent to sprint_ustack(<b>ubacktrace</b>), but more efficient (no need to translate between hex strings and final backtrace string).</p> <h2>NOTE</h2>
<p>To get (full) backtraces for user space applications and shared shared libraries not mentioned in the current script run stap with -d /path/to/exe-or-so and/or add --ldd to load all needed unwind data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-unwind</i>(3stap)</p>
