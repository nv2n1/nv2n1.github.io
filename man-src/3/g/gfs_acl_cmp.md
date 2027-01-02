---
title: "gfs_acl_cmp(3)"
name: "gfs_acl_cmp"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_cmp/"
description: "gfs_acl_cmp – compare two Gfarm ACLs"
---

<p>gfs_acl_cmp – compare two Gfarm ACLs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
int gfs_acl_cmp(gfarm_acl_t acl1, gfarm_acl_t acl2);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl1</i>, <i>acl2</i></p>
<p>An ACL structure type which is sorted.</p> <h2>RETURN VALUES</h2>
<p>If the two ACLs acl1 and acl2 are equal, this function returns 0. And if they differ, this function returns 1.</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_dup</b>(3), <b>gfs_acl_sort</b>(3), <b>gfs_acl_from_text</b>(3), <b>gfs_acl_get_file</b>(3), <b>gfs_acl_init</b>(3)</p>
