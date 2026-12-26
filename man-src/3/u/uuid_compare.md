---
title: "uuid_compare(3)"
name: "uuid_compare"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid_compare/"
description: "uuid_compare – compare whether two UUIDs are the same"
---

<p>uuid_compare – compare whether two UUIDs are the same</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uuid.h&gt;
int uuid_compare(const uuid_t uu1, const uuid_t
    uu2)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuid_compare</b>() function compares the two supplied uuid variables <i>uu1</i> and <i>uu2</i> to each other.</p> <h2>RETURN VALUE</h2>
<p>Returns an integer less than, equal to, or greater than zero if <i>uu1</i> is found, respectively, to be lexicographically less than, equal, or greater than <i>uu2</i>.</p> <h2>AUTHORS</h2>
<p>Theodore Y. Ts’o</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uuid/">uuid</a></b>(3), <b><a href="/docs/linux/man/3-uuid_clear/">uuid_clear</a></b>(3), <b><a href="/docs/linux/man/3-uuid_copy/">uuid_copy</a></b>(3), <b><a href="/docs/linux/man/3-uuid_generate/">uuid_generate</a></b>(3), <b><a href="/docs/linux/man/3-uuid_is_null/">uuid_is_null</a></b>(3), <b><a href="/docs/linux/man/3-uuid_parse/">uuid_parse</a></b>(3), <b><a href="/docs/linux/man/3-uuid_unparse/">uuid_unparse</a></b>(3)</p> <h2>AVAILABILITY</h2>
<p>The <b>libuuid</b> library is part of the util-linux package since version 2.15.1. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
