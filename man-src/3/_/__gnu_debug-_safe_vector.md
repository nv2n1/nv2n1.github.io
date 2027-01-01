---
title: "__gnu_debug::_Safe_vector(3)"
name: "__gnu_debug-_safe_vector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_vector/"
description: "__gnu_debug::_Safe_vector< _SafeSequence, _BaseSequence > – Base class for Debug Mode vector."
---

<p>__gnu_debug::_Safe_vector&lt; _SafeSequence, _BaseSequence &gt; – Base class for Debug Mode vector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vector&gt;</code></pre><p>Inherited by std::__debug::vector&lt; _Tp, _Allocator &gt;.</p><h3>Protected Member Functions</h3><p>_Safe_vector (_Safe_vector &amp;&amp;__x) noexcept _Safe_vector (const _Safe_vector &amp;) noexcept _Safe_vector (size_type __n) noexcept bool _M_requires_reallocation (size_type __elements) const noexcept void _M_update_guaranteed_capacity () noexcept _Safe_vector &amp; operator= (_Safe_vector &amp;&amp;__x) noexcept _Safe_vector &amp; operator= (const _Safe_vector &amp;) noexcept</p><h3>Protected Attributes</h3><p>size_type _M_guaranteed_capacity</p><h2>Detailed Description</h2> <h3>template&lt;typename _SafeSequence, typename _BaseSequence&gt;</h3>
<p>class __gnu_debug::_Safe_vector&lt; _SafeSequence, _BaseSequence &gt;&quot;Base class for Debug Mode vector.</p>
<p>Adds information about the guaranteed capacity, which is useful for detecting code which relies on non-portable implementation details of the libstdc++ reallocation policy.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
