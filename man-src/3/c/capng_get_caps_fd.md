---
title: "capng_get_caps_fd(3)"
name: "capng_get_caps_fd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_get_caps_fd/"
description: "capng_get_caps_fd – read file-based capabilities from extended attributes"
---

<p>capng_get_caps_fd – read file-based capabilities from extended attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_get_caps_fd(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>This function will read the file based capabilities stored in extended attributes of the file that the descriptor was opened against. The bounding set is not included in file based capabilities operations. Note that this function will only work if compiled on a kernel that supports file based capabilities such as 2.6.26 and later. If the &quot;magic&quot; bit is set, then all effective capability bits are set. Otherwise the bits are cleared.</p>
 <h2>RETURN VALUE</h2>
<p>This returns 0 on success and -1 on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_apply_caps_fd</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
