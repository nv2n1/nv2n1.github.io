---
title: "gfs_acl_dup(3)"
name: "gfs_acl_dup"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_dup/"
description: "gfs_acl_dup – duplicate a Gfarm ACL structure"
---

<p>gfs_acl_dup – duplicate a Gfarm ACL structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_dup(gfarm_acl_t *acl_dst_p, gfarm_acl_t acl_src);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl_dst_p</i></p>
<p>A pointer of ACL structure type for destination.</p>
<p><i>acl_src</i></p>
<p>An ACL structure type for source.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_free</b>(3), <b>gfs_acl_get_entry</b>(3)</p>
