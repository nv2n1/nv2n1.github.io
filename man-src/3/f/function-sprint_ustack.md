---
title: "function::sprint_ustack(3)"
name: "function-sprint_ustack"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sprint_ustack/"
description: "function::sprint_ustack – Return stack for the current task from string."
---

<p>function::sprint_ustack – Return stack for the current task from string.</p> <h2>SYNOPSIS</h2>
<pre><code>    sprint_ustack:string(stk:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>stk</i></p>
<p>String with list of hexadecimal addresses for the current task.</p> <h2>DESCRIPTION</h2>
<p>Perform a symbolic lookup of the addresses in the given string, which is assumed to be the result of a prior call to <b>ubacktrace</b> for the current task.</p>
<p>Returns a simple backtrace from the given hex string. One line per address. Includes the symbol name (or hex address if symbol couldn't be resolved) and module name (if found). Includes the offset from the start of the function if found, otherwise the offset will be added to the module (if found, between brackets). Returns the backtrace as string (each line terminated by a newline character). Note that the returned stack will be truncated to MAXSTRINGLEN, to print fuller and richer stacks use print_ustack.</p> <h2>NOTE</h2>
<p>it is recommended to use <b>sprint_usyms</b> instead of this function.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-symbols</i>(3stap)</p>
