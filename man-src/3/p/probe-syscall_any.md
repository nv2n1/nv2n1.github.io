---
title: "probe::syscall_any(3)"
name: "probe-syscall_any"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-syscall_any/"
description: "probe::syscall_any – Record entry into a syscall"
---

<p>probe::syscall_any – Record entry into a syscall</p> <h2>SYNOPSIS</h2>
<pre><code>syscall_any </code></pre><h2>VALUES</h2>
<p><i>syscall_nr</i></p>
<p>number of the syscall</p>
<p><i>name</i></p>
<p>name of the syscall</p> <h2>CONTEXT</h2>
<p>The process performing the syscall</p> <h2>DESCRIPTION</h2>
<p>The syscall_any probe point is designed to be a low overhead that monitors all the syscalls entered via a kernel tracepoint. Because of the breadth of syscalls it monitors it provides no information about the syscall arguments or argstr string representation of those arguments.</p>
<p>This requires kernel 3.5+ and newer which have the kernel.trace(“sys_enter”) probe point.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::syscall_any</i>(3stap)</p>
