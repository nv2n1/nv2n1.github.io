---
title: "PX_strdup(3)"
name: "px_strdup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_strdup/"
description: "PX_strdup – duplicate a string"
---

<p>PX_strdup – duplicate a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
char * PX_strdup(pxdoc_t *pxdoc, const char *str)</code></pre><h2>DESCRIPTION</h2>
<p>Duplicates a string like <a href="/docs/linux/man/3-strdup/">strdup</a>(3) but uses the memory allocation function as passed to <b>PX_new2(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns pointer to string on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new2(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
