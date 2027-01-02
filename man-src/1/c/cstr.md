---
title: "cstr(1)"
name: "cstr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cstr/"
description: "cstr – print out string literals in C source code"
---

<p>cstr – print out string literals in C source code</p> <h2>SYNOPSIS</h2>
<pre><code>cstr [-hv] [--help] [--version] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program reads C source code files and prints out all string literals in them. Each literal starts on a new line. Escapes are not converted. Surrounding double quotes are not retained. Adjacent literals (with only white space in between) are not combined.</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, liw@iki.fi.</p>
