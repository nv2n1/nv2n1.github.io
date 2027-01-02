---
title: "gfs_acl_from_text_with_default(3)"
name: "gfs_acl_from_text_with_default"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_from_text_with_default/"
description: "gfs_acl_from_text_with_default – create a Gfarm ACL from text with default prefix"
---

<p>gfs_acl_from_text_with_default – create a Gfarm ACL from text with default prefix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_from_text_with_default(const char *str, gfarm_acl_t *acl_acc_p, gfarm_acl_t *acl_def_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>str</i></p>
<p>An ACL text string (long text form or short text form). The ACL entries can have &quot;default:&quot; prefix.</p>
<p><i>acl_acc_p</i></p>
<p>A pointer of the ACL structure type for access ACL.</p>
<p><i>acl_acc_p</i></p>
<p>A pointer of the ACL structure type for default ACL.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p><b>GFARM_ERR_INVALID_ARGUMENT</b></p>
<p>The argument str cannot be translated into an ACL.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_free</b>(3), <b>gfs_acl_to_any_text</b>(3), <b>gfs_acl_to_text</b>(3), <b>gfs_acl_from_text</b>(3)</p>
