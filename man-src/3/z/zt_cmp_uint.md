---
title: "ZT_CMP_UINT(3)"
name: "zt_cmp_uint"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_cmp_uint/"
description: "ZT_CMP_UINT, zt_cmp_uint – construct a claim of a relation between two unsigned integers"
---

<p><code>ZT_CMP_UINT</code>, <code>zt_cmp_uint</code> – construct a claim of a relation between two unsigned integers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
#define ZT_CMP_UINT(left, rel, right) \
  zt_cmp_uint( \
    ZT_CURRENT_LOCATION(), \
    zt_pack_unsigned((left), (#left)), \
    zt_pack_string((#rel), (#rel)), \
    zt_pack_unsigned((right), (#right)))
zt_claim
zt_cmp_uint(zt_location location, zt_value left, zt_value rel, zt_value right);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_cmp_uint</code>() constructs a claim of a relation between two unsigned integers. It should be used through the macro <code>ZT_CMP_UINT</code>() which passes source code location and packs arguments.</p>
<p>The relation must be one of <i>==</i>, <i>!=</i>, <i>&lt;</i>, <i>&lt;=</i>, <i>&gt;</i> or <i>&gt;=</i>.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>ZT_CMP_UINT</code>() evaluates <i>left</i> and <i>right</i> exactly once.</p> <h2>RETURN VALUES</h2>
<p>Both the macro and the function return a claim structure with the right attributes set. The returned claim is usually passed to <code>zt_check</code>() or to <code>zt_assert</code>().</p> <h2>SEE ALSO</h2>
<p>ZT_CMP_BOOL(3), ZT_CMP_RUNE(3), ZT_CMP_CSTR(3), ZT_CMP_PTR(3), ZT_CMP_UINT(3), ZT_FALSE(3), ZT_NOT_NULL(3), ZT_NULL(3), ZT_TRUE(3), zt_check(3),</p> <h2>HISTORY</h2>
<p>The <code>ZT_CMP_UINT</code>() macro and the <code>zt_cmp_uint</code>() function first appeared in libzt 0.1</p>
<p>Since libzt 0.3 <code>zt_cmp_uint</code>() internally promotes <code>left</code> and <code>right</code> arguments from <code>ZT_UNSIGNED</code> to <code>ZT_UINTMAX</code>.</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
