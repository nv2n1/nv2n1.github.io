---
title: "uuid_clear(3)"
name: "uuid_clear"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid_clear/"
description: "uuid_clear – reset value of UUID variable to the NULL value"
---

<p>uuid_clear – reset value of UUID variable to the NULL value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uuid.h&gt;
void uuid_clear(uuid_t uu);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuid_clear</b>() function sets the value of the supplied uuid variable <i>uu</i> to the NULL value.</p> <h2>AUTHORS</h2>
<p>Theodore Y. Ts’o</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uuid/">uuid</a></b>(3), <b><a href="/docs/linux/man/3-uuid_compare/">uuid_compare</a></b>(3), <b><a href="/docs/linux/man/3-uuid_copy/">uuid_copy</a></b>(3), <b><a href="/docs/linux/man/3-uuid_generate/">uuid_generate</a></b>(3), <b><a href="/docs/linux/man/3-uuid_is_null/">uuid_is_null</a></b>(3), <b><a href="/docs/linux/man/3-uuid_parse/">uuid_parse</a></b>(3), <b><a href="/docs/linux/man/3-uuid_unparse/">uuid_unparse</a></b>(3)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>libuuid</b> library is part of the util-linux package since version 2.15.1. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
