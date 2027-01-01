---
title: "function::print_usyms(3)"
name: "function-print_usyms"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-print_usyms/"
description: "function::print_usyms – Print out user stack from string"
---

<p>function::print_usyms – Print out user stack from string</p> <h2>SYNOPSIS</h2>
<pre><code>    print_usyms(callers:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>callers</i></p>
<p>String with list of hexadecimal (user) addresses</p> <h2>DESCRIPTION</h2>
<p>This function performs a symbolic lookup of the addresses in the given string, which are assumed to be the result of prior calls to <b>ustack</b>, <b>ucallers</b>, and similar functions.</p>
<p>Prints one line per address, including the address, the name of the function containing the address, and an estimate of its position within that function, as obtained by <b>usymdata</b>. Returns nothing.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-symbols</i>(3stap)</p>
