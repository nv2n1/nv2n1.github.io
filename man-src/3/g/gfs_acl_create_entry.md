---
title: "gfs_acl_create_entry(3)"
name: "gfs_acl_create_entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_create_entry/"
description: "gfs_acl_create_entry – create a new Gfarm ACL entry"
---

<p>gfs_acl_create_entry – create a new Gfarm ACL entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_create_entry(gfarm_acl_t *acl_p, gfarm_acl_entry_t *entry_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl_p</i></p>
<p>A pointer of ACL structure type to add the new entry.</p>
<p><i>entry_p</i></p>
<p>A pointer to get new ACL entry.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_init</b>(3), <b>gfs_acl_delete_entry</b>(3), <b>gfs_acl_free</b>(3), <b>gfs_acl_delete_entry</b>(3)</p>
