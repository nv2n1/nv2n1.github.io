---
title: "divide-by-zero(1)"
name: "divide-by-zero"
section: "1"
letter: "d"
url: "/docs/linux/man/1-divide-by-zero/"
description: "divide-by-zero – try to divide a number by zero and crash"
---

<p>divide-by-zero – try to divide a number by zero and crash</p> <h2>SYNOPSIS</h2>
<pre><code>divide-by-zero</code></pre><h2>DESCRIPTION</h2>
<p><b>divide-by-zero</b> tries to divide a number by zero. It will immediately exit with signal 4 (SIGILL). This program is useful to test the process core dump configuration. See the Linux kernel sysctl setting <i>kernel.core_pattern</i> and <i>fs.suid_dumpable</i> for more information. In case of using a bug reporting system like apport, this program allows testing reporting the crash and retracing it.</p> <h2>OPTIONS</h2>
<p>This program takes no options.</p> <h2>AUTHOR</h2>
<p>Benjamin Drung <a href="mailto:bdrung@posteo.de">bdrung@posteo.de</a></p>
