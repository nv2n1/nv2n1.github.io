---
title: "function::thread_indent_depth(3)"
name: "function-thread_indent_depth"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-thread_indent_depth/"
description: "function::thread_indent_depth – returns the nested-depth of the current task"
---

<p>function::thread_indent_depth – returns the nested-depth of the current task</p> <h2>SYNOPSIS</h2>
<pre><code>    thread_indent_depth:long(delta:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>delta</i></p>
<p>the amount of depth added/removed for each call</p> <h2>DESCRIPTION</h2>
<p>This function returns an integer equal to the nested function-call depth starting from the outermost initial level. This function is useful for saving space (consumed by whitespace) in traces with long nested function calls. Use this function in a similar fashion to <b>thread_indent</b>, i.e., in call-probe, use thread_indent_depth(1) and in return-probe, use thread_indent_depth(-1)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::indent</i>(3stap)</p>
