---
title: "__gnu_pbds::sample_trie_access_traits(3)"
name: "__gnu_pbds-sample_trie_access_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_trie_access_traits/"
description: "__gnu_pbds::sample_trie_access_traits – A sample trie element access traits."
---

<p>__gnu_pbds::sample_trie_access_traits – A sample trie element access traits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_trie_access_traits.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>enum { max_size }
typedef std::string::const_iterator const_iterator
typedef char e_type
Element type. typedef rebind_traits&lt; _Alloc, key_type &gt;::const_reference key_const_reference
typedef std::string key_type
typedef std::size_t size_type</code></pre><h3>Static Public Member Functions</h3><p>static const_iterator begin (key_const_reference) Returns a const_iterator to the first element of r_key. static size_type e_pos (e_type) Maps an element to a position. static const_iterator end (key_const_reference) Returns a const_iterator to the after-last element of r_key.</p><h2>Detailed Description</h2>
<p>A sample trie element access traits.</p> <h2>Member Typedef Documentation</h2> <h3>typedef char <b>__gnu_pbds::sample_trie_access_traits::e_type</b></h3>
<p>Element type.</p> <h2>Member Function Documentation</h2> <h3>const_iterator __gnu_pbds::sample_trie_access_traits::begin (key_const_reference ) [inline], [static]</h3>
<p>Returns a const_iterator to the first element of r_key.</p> <h3>size_type __gnu_pbds::sample_trie_access_traits::e_pos (<b>e_type</b> ) [inline], [static]</h3>
<p>Maps an element to a position.</p> <h3>const_iterator __gnu_pbds::sample_trie_access_traits::end (key_const_reference ) [inline], [static]</h3>
<p>Returns a const_iterator to the after-last element of r_key.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
