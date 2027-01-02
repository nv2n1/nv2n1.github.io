---
title: "gfs_acl_set_qualifier(3)"
name: "gfs_acl_set_qualifier"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_set_qualifier/"
description: "gfs_acl_set_qualifier – set the qualifier of a Gfarm ACL entry"
---

<p>gfs_acl_set_qualifier – set the qualifier of a Gfarm ACL entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_set_qualifier(gfarm_acl_entry_t entry_d, const char *qualifier);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>entry_d</i></p>
<p>An ACL entry.</p>
<p><i>qualifier</i></p>
<p>A qualifier string (username or groupname) which is duplicated for the ACL entry.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_create_entry</b>(3), <b>gfs_acl_free</b>(3), <b>gfs_acl_get_entry</b>(3), <b>gfs_acl_get_permset</b>(3), <b>gfs_acl_set_permset</b>(3), <b>gfs_acl_get_tag_type</b>(3), <b>gfs_acl_set_tag_type</b>(3), <b>gfs_acl_get_qualifier</b>(3)</p>
