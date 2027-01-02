---
title: "gfs_acl_equiv_mode(3)"
name: "gfs_acl_equiv_mode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_equiv_mode/"
description: "gfs_acl_equiv_mode – check for an equivalent Gfarm ACL"
---

<p>gfs_acl_equiv_mode – check for an equivalent Gfarm ACL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_equiv_mode(gfarm_acl_t acl, gfarm_mode_t *mode_p, int *is_not_equiv_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p>
<p><i>mode_p</i></p>
<p>If the pointer <i>mode_p</i> is not NULL, the value pointed to by <i>mode_p</i> is set to the value that defines the same owner/group/other permissions as contained in the ACL.</p>
<p><i>is_not_equiv_p</i></p>
<p>If the pointer <i>is_not_equiv_p</i> is not NULL, the value pointed to by <i>is_not_equiv_p</i> is set to 0 (the <i>acl</i> is an equivalent ACL) or 1 (the <i>acl</i> is not an equivalent ACL).</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_from_mode</b>(3)</p>
