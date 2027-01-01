---
title: "pegrep(1)"
name: "pegrep"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pegrep/"
description: "pegrep – multi-line perl-regexp grep"
---

<p>pegrep – multi-line perl-regexp grep</p> <h2>Syntax</h2>
<p><b>pegrep</b> <i>pattern</i> <i>file</i>...</p> <h2>Description</h2>
<p>Greps in a set of files for a given Perl regular expression pattern, spanning multiple lines, and shows the result with one line before and after for context.</p> <h2>Examples</h2>
<pre>	pegrep '}[\s\n]*else[\s\n]*{' $(find . -type f -name &quot;*.cpp&quot;)</pre> <h2>See also</h2>
<p><b>hxtools</b>(7), <b>pesubst</b>(1)</p>
