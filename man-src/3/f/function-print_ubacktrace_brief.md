---
title: "function::print_ubacktrace_brief(3)"
name: "function-print_ubacktrace_brief"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-print_ubacktrace_brief/"
description: "function::print_ubacktrace_brief – Print stack back trace for current user-space task."
---

<p>function::print_ubacktrace_brief – Print stack back trace for current user-space task.</p> <h2>SYNOPSIS</h2>
<pre><code>    print_ubacktrace_brief()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Equivalent to <b>print_ubacktrace</b>, but output for each symbol is shorter (just name and offset, or just the hex address of no symbol could be found).</p> <h2>NOTE</h2>
<p>To get (full) backtraces for user space applications and shared shared libraries not mentioned in the current script run stap with -d /path/to/exe-or-so and/or add --ldd to load all needed unwind data.</p>
