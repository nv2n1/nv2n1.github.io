---
title: "std::pointer_traits(3)"
name: "std-pointer_traits"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-pointer_traits/"
description: "std::pointer_traits< _Ptr > – Uniform interface to all pointer-like types."
---

<p>std::pointer_traits&lt; _Ptr &gt; – Uniform interface to all pointer-like types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ptr_traits.h&gt;</code></pre><h3>Public Types</h3><p>using difference_type The type used to represent the difference between two pointers. using pointer The pointer type. template&lt;typename _Up&gt; using rebind A pointer to a different type.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Ptr&gt;</h3>
<p>struct std::pointer_traits&lt; _Ptr &gt;&quot;Uniform interface to all pointer-like types.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Ptr&gt; using <b>std::pointer_traits</b>&lt; _Ptr &gt;::difference_type</h3>
<p>The type used to represent the difference between two pointers.</p> <h3>template&lt;typename _Ptr&gt; using <b>std::pointer_traits</b>&lt; _Ptr &gt;::pointer</h3>
<p>The pointer type.</p> <h3>template&lt;typename _Ptr&gt; template&lt;typename _Up&gt; using <b>std::pointer_traits</b>&lt; _Ptr &gt;::rebind</h3>
<p>A pointer to a different type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
