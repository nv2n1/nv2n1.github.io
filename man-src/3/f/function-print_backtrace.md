---
title: "function::print_backtrace(3)"
name: "function-print_backtrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-print_backtrace/"
description: "function::print_backtrace – Print kernel stack back trace"
---

<p>function::print_backtrace – Print kernel stack back trace</p> <h2>SYNOPSIS</h2>
<pre><code>    print_backtrace()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function is equivalent to print_stack(<b>backtrace</b>), except that deeper stack nesting may be supported. See print_ubacktrace for user-space backtrace. The function does not return a value.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-unwind</i>(3stap)</p>
