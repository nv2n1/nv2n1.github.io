---
title: "std::type_index(3)"
name: "std-type_index"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-type_index/"
description: "std::type_index – Class type_index."
---

<p>std::type_index – Class type_index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;typeindex&gt;</code></pre><h3>Public Member Functions</h3><p>type_index (const type_info &amp;__rhs) noexcept size_t hash_code () const noexcept const char * name () const noexcept bool operator!= (const type_index &amp;__rhs) const noexcept bool operator&lt; (const type_index &amp;__rhs) const noexcept bool operator&lt;= (const type_index &amp;__rhs) const noexcept bool operator== (const type_index &amp;__rhs) const noexcept bool operator&gt; (const type_index &amp;__rhs) const noexcept bool operator&gt;= (const type_index &amp;__rhs) const noexcept</p><h2>Detailed Description</h2>
<p>Class type_index.</p>
<p>The class type_index provides a simple wrapper for type_info which can be used as an index type in associative containers (23.6) and in unordered associative containers (23.7).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
