---
title: "gfs_acl_entries(3)"
name: "gfs_acl_entries"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_entries/"
description: "gfs_acl_entries – return the number of entries in a Gfarm ACL"
---

<p>gfs_acl_entries – return the number of entries in a Gfarm ACL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
int gfs_acl_entries(gfarm_acl_t acl);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p> <h2>RETURN VALUES</h2>
<p>This function returns the number of entries in <i>acl</i>.</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_from_text</b>(3), <b>gfs_acl_get_file</b>(3), <b>gfs_acl_init</b>(3), <b>gfs_acl_create_entry</b>(3)</p>
