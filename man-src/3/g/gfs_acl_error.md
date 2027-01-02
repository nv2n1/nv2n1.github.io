---
title: "gfs_acl_error(3)"
name: "gfs_acl_error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_error/"
description: "gfs_acl_error – convert a Gfarm ACL error code to a text message"
---

<p>gfs_acl_error – convert a Gfarm ACL error code to a text message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
const char * gfs_acl_error(int acl_check_err_code);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl_check_err_code</i></p>
<p>A error code returned by <b>gfs_acl_check</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If the acl_check_err_code is <i>GFARM_ACL_MULTI_ERROR</i>, &quot;Multiple entries&quot; is returned. If the acl_check_err_code is <i>GFARM_ACL_DUPLICATE_ERROR</i>, &quot;Duplicate entries&quot; is returned. If the acl_check_err_code is <i>GFARM_ACL_MISS_ERROR</i>, &quot;Missing or wrong entry&quot; is returned. If the acl_check_err_code is <i>GFARM_ACL_ENTRY_ERROR</i>, &quot;Invalid entry type&quot; is returned. &quot;No error&quot; is returned otherwise.</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_check</b>(3), <b>gfs_acl_valid</b>(3)</p>
