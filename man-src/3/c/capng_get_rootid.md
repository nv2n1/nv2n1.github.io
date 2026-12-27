---
title: "capng_get_rootid(3)"
name: "capng_get_rootid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_get_rootid/"
description: "capng_get_rootid – get namespace root id"
---

<p>capng_get_rootid – get namespace root id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
uid_t capng_get_rootid(void);</code></pre><h2>DESCRIPTION</h2>
<p>capng_get_rootid gets the rootid for file capabilities operations. The value is a host-endian user ID in the caller's user namespace.</p>
 <h2>RETURN VALUE</h2>
<p>If V3 file capabilities have not been selected, or the kernel does not support them, it returns CAPNG_UNSET_ROOTID. Otherwise it returns the namespace root user ID.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_get_caps_fd</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
