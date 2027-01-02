---
title: "ZT_FALSE(3)"
name: "zt_false"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_false/"
description: "ZT_FALSE, zt_false – construct a claim that a value is false"
---

<p><code>ZT_FALSE</code>, <code>zt_false</code> – construct a claim that a value is false</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
#define ZT_FALSE(value) \
  zt_false( \
    ZT_CURRENT_LOCATION(), \
    zt_pack_boolean((value), #value)) \
zt_claim
zt_false(zt_location location, zt_value value);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_false</code>() constructs a claim that a given value is false. It should be used through the macro <code>ZT_FALSE</code>(), which passes source code location and packs argument.</p>
<p><code>zt_false</code>() can be used to check custom properties by calling arbitrary verification logic. The disadvantage of this approach is that on failure, the error message cannot precisely explain the problem.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>ZT_FALSE</code>() evaluates <i>value</i> only once.</p> <h2>RETURN VALUES</h2>
<p>Both the macro and the function return a claim structure with the right attributes set. The returned claim is usually passed to <code>zt_check</code>() or to <code>zt_assert</code>().</p> <h2>SEE ALSO</h2>
<p>ZT_CMP_BOOL(3), ZT_CMP_RUNE(3), ZT_CMP_CSTR(3), ZT_CMP_INT(3), ZT_CMP_PTR(3), ZT_CMP_UINT(3), ZT_FALSE(3), ZT_NOT_NULL(3), ZT_NULL(3), zt_check(3),</p> <h2>HISTORY</h2>
<p>The <code>ZT_FALSE</code>() macro and the <code>zt_false</code>() function first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
