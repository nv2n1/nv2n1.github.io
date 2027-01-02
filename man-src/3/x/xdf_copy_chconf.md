---
title: "xdf_copy_chconf(3)"
name: "xdf_copy_chconf"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_copy_chconf/"
description: "xdf_copy_chconf – Configure a channel according to a template"
---

<p>xdf_copy_chconf – Configure a channel according to a template</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_copy_chconf(struct xdfch* dst, const struct xdfch* src);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_copy_chconf</b>() configure the channel referenced by <i>dst</i> using the information described by <i>src</i>.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of success, -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>xdf_set_chconf</b>(3), <b>xdf_get_chconf</b>(3)</p>
