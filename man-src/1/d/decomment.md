---
title: "decomment(1)"
name: "decomment"
section: "1"
letter: "d"
url: "/docs/linux/man/1-decomment/"
description: "decomment – remove comments from C and C++ files"
---

<p>decomment – remove comments from C and C++ files</p> <h2>SYNOPSIS</h2>
<pre><code>decomment [file(s)]</code></pre><h2>DESCRIPTION</h2>
<p><i>decomment</i> processes the named files, or standard input if none are named, copying their contents to standard output with comments removed. Line numbers in the input file(s) and out file(s) are unchanged, that is, if main() occurs on line 40 in the input, it will also appear on line 40 in the output despite comment removal.</p> <h2>APPLICATIONS</h2>
<p><i>decomment</i> may be used to remove comments in order to simply other programs which process source code.</p> <h2>DIAGNOSTICS</h2>
<p>No parsing-related diagnostics.</p>  <h2>AUTHOR</h2>
<p>Paul Bame</p>
 <h2>SEE ALSO</h2>
<p><i>pmccabe</i>(1), <i>codechanges</i>(1)</p>
