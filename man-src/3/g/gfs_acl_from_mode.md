---
title: "gfs_acl_from_mode(3)"
name: "gfs_acl_from_mode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_from_mode/"
description: "gfs_acl_from_mode – create a Gfarm ACL from file permission bits"
---

<p>gfs_acl_from_mode – create a Gfarm ACL from file permission bits</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_from_mode(gfarm_mode_t mode, gfarm_acl_t *acl_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>mode</i></p>
<p>Permission bits.</p>
<p><i>acl_p</i></p>
<p>A pointer of an ACL structure type.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_from_mode</b>(3), <b>gfs_acl_from_text</b>(3)</p>
