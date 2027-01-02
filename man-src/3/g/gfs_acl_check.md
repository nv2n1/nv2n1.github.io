---
title: "gfs_acl_check(3)"
name: "gfs_acl_check"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_check/"
description: "gfs_acl_check – check a Gfarm ACL for validity"
---

<p>gfs_acl_check – check a Gfarm ACL for validity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_check(gfarm_acl_t acl, int *last_p, int *acl_check_err_code_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type which is sorted.</p>
<p><i>last_p</i></p>
<p>If this last_p is not NULL, the <b>gfs_acl_check</b>(3) function assigns the number of the ACL entry at which the error was detected to the value pointed to by this last_p.</p>
<p><i>acl_check_err_code</i></p>
<p><i>GFARM_ACL_MULTI_ERROR</i> or <i>GFARM_ACL_DUPLICATE_ERROR</i> or <i>GFARM_ACL_MISS_ERROR</i> or <i>GFARM_ACL_ENTRY_ERROR</i>.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_error</b>(3), <b>gfs_acl_sort</b>(3), <b>gfs_acl_valid</b>(3)</p>
