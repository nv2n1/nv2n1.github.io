---
title: "strtabify(3)"
name: "strtabify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtabify/"
description: "strtabify – convert runs of spaces and tabs to tabs"
---

<p>strtabify – convert runs of spaces and tabs to tabs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strtabify(char *str, size_t tabsize);</code></pre><h2>DESCRIPTION</h2>
<p><i>strtabify</i> will converts spaces and tabs to tabs and spaces (using the minimal amount of spaces required, possibly none), while preserving indentation. Tab positions are set every <i>tabsize</i> columns.</p> <h2>RETURN VALUE</h2>
<p><i>strtabify</i> will return its first argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), struntabify(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
