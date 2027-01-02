---
title: "strmtrim(3)"
name: "strmtrim"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strmtrim/"
description: "strmtrim – replace multiple white spaces with single blanks within string"
---

<p>strmtrim – replace multiple white spaces with single blanks within string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strmtrim(char *str);</code></pre><h2>DESCRIPTION</h2>
<p><i>strmtrim</i> will replace every run of whitespace characters (as defined by <i><a href="/docs/linux/man/3-isspace/">isspace</a></i>(3)) with a single blank. It will not touch leading and trailing whitespace (use <i>strltrim</i>(3) and <i>strrtrim</i>(3) for those).</p> <h2>RETURN VALUE</h2>
<p><i>strmtrim</i> will return the value of its argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), strtrim(3), strltrim(3), strrtrim(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
