---
title: "capng_apply_caps_fd(3)"
name: "capng_apply_caps_fd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_apply_caps_fd/"
description: "capng_apply_caps_fd – write file-based capabilities to extended attributes"
---

<p>capng_apply_caps_fd – write file-based capabilities to extended attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_apply_caps_fd(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>This function will write the file based capabilities to the extended attributes of the file that the descriptor was opened against. The bounding set is not included in file based capabilities operations. Note that this function will only work if compiled on a kernel that supports file based capabilities such as 2.6.2 6 and later.</p>
 <h2>RETURN VALUE</h2>
<p>This returns 0 on success, -1 if something besides a regular file is passed or the extended attribute operation fails, and -2 if the file capability data cannot be serialized.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_get_caps_fd</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
