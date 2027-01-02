---
title: "strzap(3)"
name: "strzap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strzap/"
description: "strzap – remove pattern from beginning of string, if it is there"
---

<p>strzap – remove pattern from beginning of string, if it is there</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int strzap(char *str, const char *pat);</code></pre><h2>DESCRIPTION</h2>
<p><i>strzap</i> compares the beginning of <i>str</i> with all of <i>pat</i>, and if they are the same, it removes the beginning from <i>str</i>.</p> <h2>RETURN VALUE</h2>
<p><i>strzap</i> returns non-zero if it removed anything, 0 if not.</p> <h2>SEE ALSO</h2>
<p>publib(3), strendzap(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
