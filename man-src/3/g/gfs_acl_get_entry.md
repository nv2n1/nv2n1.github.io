---
title: "gfs_acl_get_entry(3)"
name: "gfs_acl_get_entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_get_entry/"
description: "gfs_acl_get_entry – get a Gfarm ACL entry"
---

<p>gfs_acl_get_entry – get a Gfarm ACL entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_get_entry(gfarm_acl_t acl, int entry_id, gfarm_acl_entry_t *entry_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p>
<p><i>entry_id</i></p>
<p>GFARM_ACL_FIRST_ENTRY (to get first ACL entry) or GFARM_ACL_NEXT_ENTRY (to get next ACL entry).</p>
<p><i>entry_p</i></p>
<p>Pointer to get the ACL entry.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_SUCH_OBJECT</b></p>
<p>The ACL does not have ACL entries anymore. (End of ACL)</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_calc_mask</b>(3), <b>gfs_acl_create_entry</b>(3), <b>gfs_acl_delete_entry</b>(3), <b>gfs_acl_get_file</b>(3)</p>
