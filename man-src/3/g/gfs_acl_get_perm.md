---
title: "gfs_acl_get_perm(3)"
name: "gfs_acl_get_perm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_get_perm/"
description: "gfs_acl_get_perm – test for a permission in a Gfarm ACL permission set"
---

<p>gfs_acl_get_perm – test for a permission in a Gfarm ACL permission set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_get_perm(gfarm_acl_permset_t permset_d, gfarm_acl_perm_t perm, int *bool_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>permset_d</i></p>
<p>An ACL permission set.</p>
<p><i>perm</i></p>
<p>GFARM_ACL_READ or GFARM_ACL_WRITE or GFARM_ACL_EXECUTE.</p>
<p><i>bool_p</i></p>
<p>If *bool_p is 1, the ACL permission set has the perm. If *bool_p is 0, the ACL permission set does not have the perm.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_add_perm</b>(3), <b>gfs_acl_clear_perms</b>(3), <b>gfs_acl_delete_perm</b>(3), <b>gfs_acl_get_permset</b>(3), <b>gfs_acl_set_permset</b>(3)</p>
