---
title: "cxl_new(3)"
name: "cxl_new"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cxl_new/"
description: "cxl_new – Create a new library context object that acts as a handle for all library operations"
---

<p>cxl_new – Create a new library context object that acts as a handle for all library operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cxl/libcxl.h&gt;
int cxl_new(struct cxl_ctx **ctx);</code></pre><h2>DESCRIPTION</h2>
<p>Instantiates a new library context, and stores an opaque pointer in ctx. The context is freed by linklibcxl:cxl_unref[3], i.e. cxl_new(3) implies an internal linklibcxl:cxl_ref[3].</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, and a negative errno on failure. Possible error codes are:</p>

<p>•-ENOMEM</p>

<p>•-ENXIO</p> <h2>EXAMPLE</h2>
<p>See example usage in test/libcxl.c</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>linklibcxl:cxl_ref[3], linklibcxl:cxl_unref[3]</p>
