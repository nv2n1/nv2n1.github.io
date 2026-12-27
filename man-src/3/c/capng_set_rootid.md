---
title: "capng_set_rootid(3)"
name: "capng_set_rootid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_set_rootid/"
description: "capng_set_rootid – set namespace root id"
---

<p>capng_set_rootid – set namespace root id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_set_rootid(uid_t rootid);</code></pre><h2>DESCRIPTION</h2>
<p>capng_set_rootid sets the root user ID for file capabilities operations. The value is host-endian and relative to the caller's user namespace. Pass CAPNG_UNSET_ROOTID to clear a previously selected namespace root ID and go back to writing regular V2 file capabilities. Other values select V3 file capabilities; the kernel validates and maps the user ID when the capabilities are written.</p>
 <h2>RETURN VALUE</h2>
<p>On success, it returns 0. It returns -1 if there is an internal error or the kernel headers used to build the library do not support V3 file capabilities.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_apply_caps_fd</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
