---
title: "libmawk_initialize(3)"
name: "libmawk_initialize"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_initialize/"
description: "libmawk_initialize – create a new libmawk context"
---

<p>libmawk_initialize – create a new libmawk context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
mawk_state_t *libmawk_initialize(int s, char *argv[]);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_initialize</b>() function returns a pointer to a newly created libmawk context. Any amount of libmawk contexts can live in parallel in an application. Arguments are the same as for a command line mawk session. Scripts are loaded (either from command line or from files using -f), variables are set (with -v), special options are set (with -W), etc.</p> <h2>RETURN VALUE</h2>
<p>A pointer to a new libmawk context or NULL on error.</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_uninitialize</b>(3libmawk),</p>
