---
title: "ZT_CMP_BOOL(3)"
name: "zt_cmp_bool"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_cmp_bool/"
description: "ZT_CMP_BOOL, zt_cmp_bool – construct a claim of a relation between two booleans"
---

<p><code>ZT_CMP_BOOL</code>, <code>zt_cmp_bool</code> – construct a claim of a relation between two booleans</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
#define ZT_CMP_BOOL(left, rel, right) \
  zt_cmp_bool( \
    ZT_CURRENT_LOCATION(), \
    zt_pack_boolean((left), (#left)), \
    zt_pack_string((#rel), (#rel)), \
    zt_pack_boolean((right), (#right)))
zt_claim
zt_cmp_bool(zt_location location, zt_value left, zt_value rel, zt_value right);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_cmp_bool</code>() constructs a claim of a relation between two booleans. It should be used through the macro <code>ZT_CMP_BOOL</code>() which passes source code location and packs arguments.</p>
<p>The relation must be either <i>==</i> or <i>!=</i>.</p>
<p>It may be more natural to use <code>ZT_TRUE</code>() or <code>ZT_FALSE</code>() instead.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>ZT_CMP_BOOL</code>() evaluates <i>left</i> and <i>right</i> exactly once.</p> <h2>RETURN VALUES</h2>
<p>Both the macro and the function return a claim structure with the right attributes set. The returned claim is usually passed to <code>zt_check</code>() or to <code>zt_assert</code>().</p> <h2>SEE ALSO</h2>
<p>ZT_CMP_RUNE(3), ZT_CMP_CSTR(3), ZT_CMP_INT(3), ZT_CMP_PTR(3), ZT_CMP_UINT(3), ZT_FALSE(3), ZT_NOT_NULL(3), ZT_NULL(3), ZT_TRUE(3), zt_check(3),</p> <h2>HISTORY</h2>
<p>The <code>ZT_CMP_BOOL</code>() macro and the <code>zt_cmp_bool</code>() function first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
