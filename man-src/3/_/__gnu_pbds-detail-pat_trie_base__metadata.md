---
title: "__gnu_pbds::detail::pat_trie_base__Metadata(3)"
name: "__gnu_pbds-detail-pat_trie_base__metadata"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__metadata/"
description: "__gnu_pbds::detail::pat_trie_base::_Metadata< Metadata, _Alloc > – Metadata base primary template."
---

<p>__gnu_pbds::detail::pat_trie_base::_Metadata&lt; Metadata, _Alloc &gt; – Metadata base primary template.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef detail::rebind_traits&lt; _Alloc, Metadata &gt;::const_reference const_reference
typedef Metadata metadata_type</code></pre><h3>Public Member Functions</h3><p>const_reference get_metadata () const</p><h3>Public Attributes</h3><p>metadata_type m_metadata</p><h2>Detailed Description</h2> <h3>template&lt;typename Metadata, typename _Alloc&gt;</h3>
<p>struct __gnu_pbds::detail::pat_trie_base::_Metadata&lt; Metadata, _Alloc &gt;&quot;Metadata base primary template.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
