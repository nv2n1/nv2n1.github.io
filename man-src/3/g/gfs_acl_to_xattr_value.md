---
title: "gfs_acl_to_xattr_value(3)"
name: "gfs_acl_to_xattr_value"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_to_xattr_value/"
description: "gfs_acl_to_xattr_value – convert a Gfarm ACL to binary data for Gfarm extended attribute"
---

<p>gfs_acl_to_xattr_value – convert a Gfarm ACL to binary data for Gfarm extended attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_to_xattr_value(gfarm_acl_t acl, void **xattr_value_p, size_t *size_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type which is sorted.</p>
<p><i>xattr_value_p</i></p>
<p>A pointer to the converted binary data.</p>
<p><i>size_p</i></p>
<p>A value pointed to by <i>size_p</i> is set to the length of the converted binary data.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_sort</b>(3), <b>gfs_acl_set_file</b>(3), <b>gfs_setxattr</b>(3), <b>gfs_acl_from_xattr_value</b>(3)</p>
