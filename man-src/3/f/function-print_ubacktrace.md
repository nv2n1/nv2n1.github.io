---
title: "function::print_ubacktrace(3)"
name: "function-print_ubacktrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-print_ubacktrace/"
description: "function::print_ubacktrace – Print stack back trace for current user-space task."
---

<p>function::print_ubacktrace – Print stack back trace for current user-space task.</p> <h2>SYNOPSIS</h2>
<pre><code>1) print_ubacktrace()
2) print_ubacktrace(pc:long,sp:long,fp:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>pc</i></p>
<p>override PC</p>
<p><i>sp</i></p>
<p>override SP</p>
<p><i>fp</i></p>
<p>override FP</p> <h2>DESCRIPTION</h2>
<p>1)</p>
<p>2) Equivalent to print_ustack(<b>ubacktrace</b>), except that deeper stack nesting may be supported. Returns nothing. See <b>print_backtrace</b> for kernel backtrace.</p>
<p>Equivalent to <b>print_ubacktrace</b>, but it performs the backtrace using the pc, sp, and fp provided. Useful</p> <h2>NOTE</h2>
<p>To get (full) backtraces for user space applications and shared shared libraries not mentioned in the current script run stap with -d /path/to/exe-or-so and/or add --ldd to load all needed unwind data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-unwind</i>(3stap)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-unwind</i>(3stap)</p>
