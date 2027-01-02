---
title: "ZT_NOT_NULL(3)"
name: "zt_not_null"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_not_null/"
description: "ZT_NOT_NULL, zt_not_null – construct a claim that a pointer is not NULL"
---

<p><code>ZT_NOT_NULL</code>, <code>zt_not_null</code> – construct a claim that a pointer is not NULL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
#define ZT_NOT_NULL(value) \
  zt_not_null( \
    ZT_CURRENT_LOCATION(), \
    zt_pack_pointer((value), #value))
zt_claim
zt_not_null(zt_location location, zt_value value);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_not_null</code>() constructs a claim that a given pointer is not NULL. It should be used through the macro <code>ZT_NOT_NULL</code>(), which passes source code location and packs argument.</p>
<p><code>ZT_NOT_NULL</code>() can be useful, when coupled with <code>zt_assert</code>(), to ensure that an object was correctly produced, allocated or returned and that the reminder of the test can inspect its properties using <code>zt_check</code>().</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>ZT_NOT_NULL</code>() evaluates <i>value</i> only once.</p> <h2>RETURN VALUES</h2>
<p>Both the macro and the function return a <code>zt_claim</code> structure with the appropriate attributes set. The returned claim is usually passed to <code>zt_check</code>() or to <code>zt_assert</code>().</p> <h2>SEE ALSO</h2>
<p>zt_assert(3), zt_check(3), zt_claim(3), ZT_CMP_BOOL(3), ZT_CMP_RUNE(3), ZT_CMP_CSTR(3), ZT_CMP_INT(3), ZT_CMP_PTR(3), ZT_CMP_UINT(3), ZT_FALSE(3), ZT_NOT_NULL(3), ZT_NOT_NULL(3) zt_value(3),</p> <h2>HISTORY</h2>
<p>The <code>ZT_NOT_NULL</code>() macro and the <code>zt_not_null</code>() function first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
