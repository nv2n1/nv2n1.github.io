---
title: "rindex(3)"
name: "rindex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rindex/"
description: "index, rindex – string search character"
---

<p>index, rindex – string search character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;strings.h&gt;
[[deprecated]] char *index(const char *s, int c);
[[deprecated]] char *rindex(const char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p><b>index</b>() is identical to <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3); user the latter instead.</p>
<p><b>rindex</b>() is identical to <b><a href="/docs/linux/man/3-strrchr/">strrchr</a></b>(3); use the latter instead.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD; marked as LEGACY in POSIX.1-2001; removed in POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-strrchr/">strrchr</a></b>(3)</p>
