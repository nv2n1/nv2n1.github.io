---
title: "rmccmt(1)"
name: "rmccmt"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmccmt/"
description: "rmccmt – remove comments from C and C++ programs"
---

<p>rmccmt – remove comments from C and C++ programs</p> <h2>SYNOPSIS</h2>
<pre><code>rmccmt [-n] [-c] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program removes comments from C source code, both traditional and C++ style comments. Each traditional comment is replaced with one space, and C++ style comment is replaced with a newline. With the `-n' option, newlines inside traditional C comments are kept. With the '-c' option, code is removed and comments kept.</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, liw@iki.fi.</p>
