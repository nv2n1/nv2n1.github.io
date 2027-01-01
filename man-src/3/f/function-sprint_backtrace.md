---
title: "function::sprint_backtrace(3)"
name: "function-sprint_backtrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sprint_backtrace/"
description: "function::sprint_backtrace – Return stack back trace as string"
---

<p>function::sprint_backtrace – Return stack back trace as string</p> <h2>SYNOPSIS</h2>
<pre><code>    sprint_backtrace:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Returns a simple (kernel) backtrace. One line per address. Includes the symbol name (or hex address if symbol couldn't be resolved) and module name (if found). Includes the offset from the start of the function if found, otherwise the offset will be added to the module (if found, between brackets). Returns the backtrace as string (each line terminated by a newline character). Note that the returned stack will be truncated to MAXSTRINGLEN, to print fuller and richer stacks use <b>print_backtrace</b>. Equivalent to sprint_stack(<b>backtrace</b>), but more efficient (no need to translate between hex strings and final backtrace string).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-unwind</i>(3stap)</p>
