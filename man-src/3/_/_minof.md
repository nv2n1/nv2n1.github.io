---
title: "_Minof(3)"
name: "_minof"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_minof/"
description: "_Maxof, _Minof – limits of an integer type"
---

<p>_Maxof, _Minof – limits of an integer type</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>T _Maxof(typename T);
T _Minof(typename T);</code></pre><h2>DESCRIPTION</h2>
<p>These operators return the maximum or minimum representable value of the operand integer type.</p>
<p>If the operand is not an integer type, it produces a compilation error.</p> <h2>RETURN VALUE</h2>
<p>The maximum or minimum representable value of the operand integer type.</p>
<p>The result is an integer constant expression of the same type as the operand.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gcc 16.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;assert.h&gt;
#include &lt;limits.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
	static_assert(_Maxof(long) == LONG_MAX);
	exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-operator/">operator</a></b>(7)</p>
