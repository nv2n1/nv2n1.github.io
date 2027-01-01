---
title: "function::print_ubacktrace_fileline(3)"
name: "function-print_ubacktrace_fileline"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-print_ubacktrace_fileline/"
description: "function::print_ubacktrace_fileline – Print stack back trace for current user-space task."
---

<p>function::print_ubacktrace_fileline – Print stack back trace for current user-space task.</p> <h2>SYNOPSIS</h2>
<pre><code>1) print_ubacktrace_fileline()
2) print_ubacktrace_fileline(pc:long,sp:long,fp:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>pc</i></p>
<p>override PC</p>
<p><i>sp</i></p>
<p>override SP</p>
<p><i>fp</i></p>
<p>override FP</p> <h2>DESCRIPTION</h2>
<p>1)</p>
<p>2) Equivalent to<b>print_ubacktrace</b>, but output for each symbol is longer including file names and line numbers.</p>
<p>Equivalent to <b>print_ubacktrace_fileline</b>, but it performs the backtrace using the pc, sp, and fp passed in.</p> <h2>NOTE</h2>
<p>To get (full) backtraces for user space applications and shared shared libraries not mentioned in the current script run stap with -d /path/to/exe-or-so and/or add --ldd to load all needed unwind data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-unwind</i>(3stap)</p>
