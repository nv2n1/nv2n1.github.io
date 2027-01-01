---
title: "function::sprint_usyms(3)"
name: "function-sprint_usyms"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-sprint_usyms/"
description: "function::sprint_usyms – Return stack for user addresses from string"
---

<p>function::sprint_usyms – Return stack for user addresses from string</p> <h2>SYNOPSIS</h2>
<pre><code>    sprint_usyms(callers:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>callers</i></p>
<p>String with list of hexadecimal (user) addresses</p> <h2>DESCRIPTION</h2>
<p>Perform a symbolic lookup of the addresses in the given string, which are assumed to be the result of a prior calls to <b>ustack</b>, <b>ucallers</b>, and similar functions.</p>
<p>Returns a simple backtrace from the given hex string. One line per address. Includes the symbol name (or hex address if symbol couldn't be resolved) and module name (if found), as obtained from <b>usymdata</b>. Includes the offset from the start of the function if found, otherwise the offset will be added to the module (if found, between brackets). Returns the backtrace as string (each line terminated by a newline character). Note that the returned stack will be truncated to MAXSTRINGLEN, to print fuller and richer stacks use <b>print_usyms</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-symbols</i>(3stap)</p>
