---
title: "function::sprint_syms(3)"
name: "function-sprint_syms"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sprint_syms/"
description: "function::sprint_syms – Return stack for kernel addresses from string"
---

<p>function::sprint_syms – Return stack for kernel addresses from string</p> <h2>SYNOPSIS</h2>
<pre><code>    sprint_syms(callers:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>callers</i></p>
<p>String with list of hexadecimal (kernel) addresses</p> <h2>DESCRIPTION</h2>
<p>Perform a symbolic lookup of the addresses in the given string, which are assumed to be the result of a prior calls to <b>stack</b>, <b>callers</b>, and similar functions.</p>
<p>Returns a simple backtrace from the given hex string. One line per address. Includes the symbol name (or hex address if symbol couldn't be resolved) and module name (if found), as obtained from <b>symdata</b>. Includes the offset from the start of the function if found, otherwise the offset will be added to the module (if found, between brackets). Returns the backtrace as string (each line terminated by a newline character). Note that the returned stack will be truncated to MAXSTRINGLEN, to print fuller and richer stacks use <b>print_syms</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
