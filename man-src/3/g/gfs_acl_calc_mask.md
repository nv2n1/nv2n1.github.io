---
title: "gfs_acl_calc_mask(3)"
name: "gfs_acl_calc_mask"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_calc_mask/"
description: "gfs_acl_calc_mask – calculate and set the file group class mask in a Gfarm ACL"
---

<p>gfs_acl_calc_mask – calculate and set the file group class mask in a Gfarm ACL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_calc_mask(gfarm_acl_t *acl_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl_p</i></p>
<p>Pointer of ACL structure type.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_check</b>(3), <b>gfs_acl_get_entry</b>(3), <b>gfs_acl_valid</b>(3)</p>
