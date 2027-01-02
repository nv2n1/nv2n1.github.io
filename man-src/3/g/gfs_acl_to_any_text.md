---
title: "gfs_acl_to_any_text(3)"
name: "gfs_acl_to_any_text"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfs_acl_to_any_text/"
description: "gfs_acl_to_any_text – convert a Gfarm ACL to text"
---

<p>gfs_acl_to_any_text – convert a Gfarm ACL to text</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfs_acl_to_any_text(gfarm_acl_t acl, const char *prefix, char separator, int options, char **str_p);</code></pre><h2>INPUT ARGUMENTS</h2>
<p><i>acl</i></p>
<p>An ACL structure type.</p>
<p><i>prefix</i></p>
<p>If the argument <i>prefix</i> is not NULL, each entry can have this character string.</p>
<p><i>separator</i></p>
<p>ACL entries are separeted by this <i>separator</i> character.</p>
<p><i>options</i></p>
<p>Bitwise combinations of the following OPTIONS section.</p>
<p><i>str_p</i></p>
<p>A pointer to the long text form string of the ACL.</p> <h2>OPTIONS</h2>
<p><i>GFARM_ACL_TEXT_ABBREVIATE</i></p>
<p>Instead of the full tag type keywords, single letter abbreviations are used.</p>
<p><i>GFARM_ACL_TEXT_SOME_EFFECTIVE</i></p>
<p>A comment containing the effective permissions in some ACL entries.</p>
<p><i>GFARM_ACL_TEXT_ALL_EFFECTIVE</i></p>
<p>A comment containing the effective permissions in all ACL entries.</p>
<p><i>GFARM_ACL_TEXT_SMART_INDENT</i></p>
<p>If this option is used with the GFARM_ACL_TEXT_SOME_EFFECTIVE or GFARM_ACL_TEXT_ALL_EFFECTIVE option, the effective comment is aligned to column 40.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p><b>GFARM_ERR_NO_MEMORY</b></p>
<p>Insufficient memory was available.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfs_acl_free</b>(3), <b>gfs_acl_to_text</b>(3), <b>gfs_acl_from_text</b>(3)</p>
