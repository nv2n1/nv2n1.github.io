---
title: "function::print_stack(3)"
name: "function-print_stack"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-print_stack/"
description: "function::print_stack – Print out kernel stack from string"
---

<p>function::print_stack – Print out kernel stack from string</p> <h2>SYNOPSIS</h2>
<pre><code>    print_stack(stk:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>stk</i></p>
<p>String with list of hexadecimal addresses</p> <h2>DESCRIPTION</h2>
<p>This function performs a symbolic lookup of the addresses in the given string, which is assumed to be the result of a prior call to <b>backtrace</b>.</p>
<p>Print one line per address, including the address, the name of the function containing the address, and an estimate of its position within that function. Return nothing.</p> <h2>NOTE</h2>
<p>it is recommended to use <b>print_syms</b> instead of this function.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
