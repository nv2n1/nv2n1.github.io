---
title: "__gnu_pbds::detail::rc(3)"
name: "__gnu_pbds-detail-rc"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-rc/"
description: "__gnu_pbds::detail::rc< _Node, _Alloc > – Redundant binary counter."
---

<p>__gnu_pbds::detail::rc&lt; _Node, _Alloc &gt; – Redundant binary counter.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rc.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef entry_const_pointer const_iterator
typedef node_pointer entry</code></pre><h3>Public Member Functions</h3><p>rc (const rc &amp;) const const_iterator begin () const void clear () bool empty () const const const_iterator end () const void pop () void push (entry) size_type size () const void swap (rc &amp;) node_pointer top () const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Node, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::rc&lt; _Node, _Alloc &gt;&quot;Redundant binary counter.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
