---
title: "ccmtcnvt(1)"
name: "ccmtcnvt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccmtcnvt/"
description: "ccmtcnvt – convert C++ comments to C comments"
---

<p>ccmtcnvt – convert C++ comments to C comments</p> <h2>SYNOPSIS</h2>
<pre><code>ccmtcnvt [-hv] [--help] [--version] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts the C++ style comments into traditional C style comments. C++ allows comments of that begin with `//' and end with the next newline, but they weren't introduced to the C language until the 1999 version of the C standard. Some C compilers alre3ady accept these, but for those who don't, you can use this utility to convert them.</p> <h2>BUGS</h2>
<p>ccmtcnvt assumes that the input is syntactically correct C code (except for the comments).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, liw@iki.fi.</p>
