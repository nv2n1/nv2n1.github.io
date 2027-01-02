---
title: "chktri(1)"
name: "chktri"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chktri/"
description: "chktri – check for trigraphs in C source code"
---

<p>chktri – check for trigraphs in C source code</p> <h2>SYNOPSIS</h2>
<pre><code>chktri [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program looks for lines containing trigraphs in C source code. Trigraphs are a way to represent certain characters in C source code as two question marks and a third character. For example, a backslash could be represented as `??/'. For a detail specification, see section 5.2.1.1 in the ISO 9899:1990 standard or any decent C book. (You don't really want to know.)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, liw@iki.fi.</p>
