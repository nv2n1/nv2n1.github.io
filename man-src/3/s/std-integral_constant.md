---
title: "std::integral_constant(3)"
name: "std-integral_constant"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-integral_constant/"
description: "std::integral_constant< _Tp, __v > – integral_constant"
---

<p>std::integral_constant&lt; _Tp, __v &gt; – integral_constant</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherited by std::is_base_of&lt; random_access_iterator_tag, _Cat &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; _Tp, __v &gt; type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr _Tp value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, _Tp __v&gt;</h3>
<p>struct std::integral_constant&lt; _Tp, __v &gt;&quot;integral_constant</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
