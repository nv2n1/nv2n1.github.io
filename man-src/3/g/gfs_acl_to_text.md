---
title: "gfs_acl_to_text(3)"
name: "gfs_acl_to_text"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_to_text/"
description: "gfs_acl_to_text – convert a Gfarm ACL to text"
---

<p>gfs_acl_to_text – convert a Gfarm ACL to text</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_to_text(gfarm_acl_t acl, char **str_p, size_t *len_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p>
<p><i>str_p</i></p>
<p>A pointer to the long text form string of the ACL.</p>
<p><i>len_p</i></p>
<p>If this pointer is not NULL, the function returns the length of the string, not including the terminating '\0' character.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>gfs_acl_to_any_text</b>(3)</p>
