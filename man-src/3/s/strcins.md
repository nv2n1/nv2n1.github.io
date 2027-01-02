---
title: "strcins(3)"
name: "strcins"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcins/"
description: "strcins – insert a character at the beginning of a string"
---

<p>strcins – insert a character at the beginning of a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void strins(char *str, int c);</code></pre><h2>DESCRIPTION</h2>
<p><i>strcins</i> inserts the character <i>c</i> at the beginning of the string <i>str</i>. The target string must contain enough memory to hold the result.</p> <h2>SEE ALSO</h2>
<p>publib(3), strdel(3), strins(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
