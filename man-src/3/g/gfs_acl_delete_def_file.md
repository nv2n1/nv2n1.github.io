---
title: "gfs_acl_delete_def_file(3)"
name: "gfs_acl_delete_def_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_delete_def_file/"
description: "gfs_acl_delete_def_file – delete a Gfarm default ACL by filename"
---

<p>gfs_acl_delete_def_file – delete a Gfarm default ACL by filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_delete_def_file(const char *gfarm_url);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>gfarm_url</i></p>
<p>A path name in the Gfarm filesystem.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NOT_A_DIRECTORY</b></p>
<p>Files do not have a default ACL.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_get_file</b>(3), <b>gfs_acl_set_file</b>(3), <b>gfs_attr</b>(5)</p>
