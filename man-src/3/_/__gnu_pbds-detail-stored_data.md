---
title: "__gnu_pbds::detail::stored_data(3)"
name: "__gnu_pbds-detail-stored_data"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-stored_data/"
description: "__gnu_pbds::detail::stored_data< _Tv, _Th, Store_Hash > – Primary template for representation of stored data. Two types of data can be stored: value and hash."
---

<p>__gnu_pbds::detail::stored_data&lt; _Tv, _Th, Store_Hash &gt; – Primary template for representation of stored data. Two types of data can be stored: value and hash.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;types_traits.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::stored_value&lt; _Tv &gt;, and __gnu_pbds::detail::stored_hash&lt; _Th &gt;.</p><h3>Public Types</h3><pre><code>typedef _Th hash_type
typedef _Tv value_type</code></pre><h3>Public Attributes</h3><p>hash_type m_hash value_type m_value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tv, typename _Th, bool Store_Hash&gt;</h3>
<p>struct __gnu_pbds::detail::stored_data&lt; _Tv, _Th, Store_Hash &gt;&quot;Primary template for representation of stored data. Two types of data can be stored: value and hash.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
