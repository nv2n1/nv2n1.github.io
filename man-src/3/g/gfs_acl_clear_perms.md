---
title: "gfs_acl_clear_perms(3)"
name: "gfs_acl_clear_perms"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_clear_perms/"
description: "gfs_acl_clear_perms – clear all permissions from a Gfarm ACL permission set"
---

<p>gfs_acl_clear_perms – clear all permissions from a Gfarm ACL permission set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_clear_perms(gfarm_acl_permset_t permset_d);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>permset_d</i></p>
<p>An ACL permission set.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_add_perm</b>(3), <b>gfs_acl_delete_perm</b>(3), <b>gfs_acl_get_perm</b>(3), <b>gfs_acl_get_permset</b>(3), <b>gfs_acl_set_permset</b>(3)</p>
