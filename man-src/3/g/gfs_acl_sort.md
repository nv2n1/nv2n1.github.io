---
title: "gfs_acl_sort(3)"
name: "gfs_acl_sort"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_sort/"
description: "gfs_acl_sort – sort Gfarm ACL entries"
---

<p>gfs_acl_sort – sort Gfarm ACL entries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_sort(gfarm_acl_t acl);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_to_xattr_value</b>(3), <b>gfs_acl_set_file</b>(3), <b>gfs_acl_cmp</b>(3), <b>gfs_acl_valid</b>(3), <b>gfs_acl_check</b>(3)</p>
