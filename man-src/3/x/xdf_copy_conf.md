---
title: "xdf_copy_conf(3)"
name: "xdf_copy_conf"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_copy_conf/"
description: "xdf_copy_conf – Configure a xDF file according to a template"
---

<p>xdf_copy_conf – Configure a xDF file according to a template</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_copy_conf(struct xdf* dst, conf struct xdf* src);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_copy_conf</b>() configure the xDF file referenced by <i>dst</i> using the information described by <i>src</i>.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of success, -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>xdf_set_conf</b>(3), <b>xdf_get_conf</b>(3)</p>
