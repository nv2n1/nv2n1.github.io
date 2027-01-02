---
title: "gfs_acl_from_xattr_value(3)"
name: "gfs_acl_from_xattr_value"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_from_xattr_value/"
description: "gfs_acl_from_xattr_value – convert an ACL binary data of Gfarm extended attribute to a Gfarm ACL"
---

<p>gfs_acl_from_xattr_value – convert an ACL binary data of Gfarm extended attribute to a Gfarm ACL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_from_xattr_value(const void *xattr_value, size_t size, gfarm_acl_t *acl_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>xattr_value</i></p>
<p>An ACL binary data from Gfarm extended attribute.</p>
<p><i>size</i></p>
<p>The length of <i>xattr_value</i>.</p>
<p><i>acl_p</i></p>
<p>A pointer of a converted ACL.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_sort</b>(3), <b>gfs_acl_get_file</b>(3), <b>gfs_getxattr</b>(3), <b>gfs_acl_from_xattr_value</b>(3)</p>
