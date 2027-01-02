---
title: "defmt-sh(1)"
name: "defmt-sh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-defmt-sh/"
description: "defmt-c, defmt-sh – a sample ispell deformatter for C, C++, and shell sources"
---

<p>defmt-c, defmt-sh – a sample ispell deformatter for C, C++, and shell sources</p> <h2>SYNOPSIS</h2>
<pre><code>ispell -F defmt-c [ispell_options]
ispell -F defmt-sh [ispell_options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>defmt-c</b> and <b>defmt-sh</b> programs are sample deformatter provided primarily to show how to write filters for use with <b>ispell</b>(1)'s <i>-F</i> switch. They allow <b>ispell</b>(1) to be used to check C and C++ programs as well as shell scripts (and any other languages that use # for comments and both quote styles for strings).</p> <h2>SEE ALSO</h2>
<p><b>ispell</b>(1)</p> <h2>AUTHOR</h2>
<p>Geoff Kuennin &lt;geoff@cs.hmc.edu&gt;</p>
<p>This manual page was written by Robert Luberda &lt;robert@debian.org&gt; (based on deformatters/README file from the ispell source package) for the Debian project (and may be used by others).</p>
