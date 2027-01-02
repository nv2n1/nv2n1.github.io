---
title: "gfs_acl_free(3)"
name: "gfs_acl_free"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_free/"
description: "gfs_acl_free – release a Gfarm ACL structure memory"
---

<p>gfs_acl_free – release a Gfarm ACL structure memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_free(gfarm_acl_t acl);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type to free the memory space.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_to_xattr_value</b>(3), <b>gfs_acl_create_entry</b>(3), <b>gfs_acl_set_qualifier</b>(3), <b>gfs_acl_dup</b>(3), <b>gfs_acl_from_text</b>(3), <b>gfs_acl_get_file</b>(3), <b>gfs_acl_init</b>(3)</p>
