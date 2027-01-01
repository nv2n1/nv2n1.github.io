---
title: "__gnu_pbds::sample_trie_node_update(3)"
name: "__gnu_pbds-sample_trie_node_update"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_trie_node_update/"
description: "__gnu_pbds::sample_trie_node_update< Node_CItr, Node_Itr, _ATraits, _Alloc > – A sample node updator."
---

<p>__gnu_pbds::sample_trie_node_update&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt; – A sample node updator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_trie_node_update.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t metadata_type</code></pre><h3>Protected Member Functions</h3><p>sample_trie_node_update () Default constructor. void operator() (node_iterator, node_const_iterator) const Updates the rank of a node through a node_iterator node_it; end_nd_it is the end node iterator.</p><h2>Detailed Description</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::sample_trie_node_update&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;&quot;A sample node updator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; <b>__gnu_pbds::sample_trie_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::sample_trie_node_update () [protected]</h3>
<p>Default constructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; void <b>__gnu_pbds::sample_trie_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::operator() (node_iterator , node_const_iterator ) const [inline], [protected]</h3>
<p>Updates the rank of a node through a node_iterator node_it; end_nd_it is the end node iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
