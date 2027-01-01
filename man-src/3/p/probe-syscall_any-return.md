---
title: "probe::syscall_any.return(3)"
name: "probe-syscall_any-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-syscall_any-return/"
description: "probe::syscall_any.return – Record exit from a syscall"
---

<p>probe::syscall_any.return – Record exit from a syscall</p> <h2>SYNOPSIS</h2>
<pre><code>syscall_any.return </code></pre><h2>VALUES</h2>
<p><i>syscall_nr</i></p>
<p>number of the syscall</p>
<p><i>retval</i></p>
<p>return value of the syscall</p>
<p><i>name</i></p>
<p>name of the syscall</p> <h2>CONTEXT</h2>
<p>The process performing the syscall</p> <h2>DESCRIPTION</h2>
<p>The syscall_any.return probe point is designed to be a low overhead that monitors all the syscalls returns via a kernel tracepoint. Because of the breadth of syscalls it monitors it provides no information about the syscall arguments, argstr string representation of those arguments, or a string interpretation of the return value (retval).</p>
<p>This requires kernel 3.5+ and newer which have the kernel.trace(“sys_exit”) probe point.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::syscall_any</i>(3stap)</p>
