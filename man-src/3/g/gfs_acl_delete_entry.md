---
title: "gfs_acl_delete_entry(3)"
name: "gfs_acl_delete_entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_delete_entry/"
description: "gfs_acl_delete_entry – delete a Gfarm ACL entry"
---

<p>gfs_acl_delete_entry – delete a Gfarm ACL entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_delete_entry(gfarm_acl_t acl, gfarm_acl_entry_t entry_d);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p>
<p><i>entry_d</i></p>
<p>An ACL entry.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_INVALID_ARGUMENT</b></p>
<p>The ACL does not have the ACL entry.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_get_entry</b>(3), <b>gfs_acl_create_entry</b>(3)</p>
