---
title: "__gnu_pbds::trie_prefix_search_node_update(3)"
name: "__gnu_pbds-trie_prefix_search_node_update"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-trie_prefix_search_node_update/"
description: "__gnu_pbds::trie_prefix_search_node_update< Node_CItr, Node_Itr, _ATraits, _Alloc > – A node updator that allows tries to be searched for the range of values that match a certain prefix."
---

<p>__gnu_pbds::trie_prefix_search_node_update&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt; – A node updator that allows tries to be searched for the range of values that match a certain prefix.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trie_policy.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::trie_policy_base&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef access_traits::const_iterator a_const_iterator
Const element iterator. typedef _ATraits access_traits
Element access traits. typedef _Alloc allocator_type
_Alloc type. typedef node_const_iterator::value_type const_iterator
typedef node_iterator::value_type iterator
typedef base_type::key_const_reference key_const_reference
typedef base_type::key_type key_type
typedef null_type metadata_type
typedef Node_CItr node_const_iterator
typedef Node_Itr node_iterator
typedef allocator_type::size_type size_type
Size type.</code></pre><h3>Public Member Functions</h3><p>std::pair&lt; iterator, iterator &gt; prefix_range (a_const_iterator, a_const_iterator) Finds the iterator range corresponding to all values whose prefixes match [b, e). std::pair&lt; const_iterator, const_iterator &gt; prefix_range (a_const_iterator, a_const_iterator) const Finds the const iterator range corresponding to all values whose prefixes match [b, e). std::pair&lt; iterator, iterator &gt; prefix_range (key_const_reference) Finds the iterator range corresponding to all values whose prefixes match r_key. std::pair&lt; const_iterator, const_iterator &gt; prefix_range (key_const_reference) const Finds the const iterator range corresponding to all values whose prefixes match r_key.</p><h3>Protected Member Functions</h3><p>void operator() (node_iterator node_it, node_const_iterator end_nd_it) const Called to update a node's metadata.</p><h2>Detailed Description</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::trie_prefix_search_node_update&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;&quot;A node updator that allows tries to be searched for the range of values that match a certain prefix.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; typedef access_traits::const_iterator <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::a_const_iterator</h3>
<p>Const element iterator.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; typedef _ATraits <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::access_traits</h3>
<p>Element access traits.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; typedef _Alloc <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::allocator_type</h3>
<p>_Alloc type.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; typedef allocator_type::size_type <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::size_type</h3>
<p>Size type.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; void <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::operator() (node_iterator node_it, node_const_iterator end_nd_it) const [inline], [protected]</h3>
<p>Called to update a node's metadata.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; <b>std::pair</b>&lt; typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::iterator, typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::iterator &gt; <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::prefix_range (<b>a_const_iterator</b> b, <b>a_const_iterator</b> e)</h3>
<p>Finds the iterator range corresponding to all values whose prefixes match [b, e).</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; <b>std::pair</b>&lt; typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::const_iterator, typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::const_iterator &gt; <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::prefix_range (<b>a_const_iterator</b> b, <b>a_const_iterator</b> e) const</h3>
<p>Finds the const iterator range corresponding to all values whose prefixes match [b, e).</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; <b>std::pair</b>&lt; typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::iterator, typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::iterator &gt; <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::prefix_range (key_const_reference r_key)</h3>
<p>Finds the iterator range corresponding to all values whose prefixes match r_key.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; <b>std::pair</b>&lt; typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::const_iterator, typename <b>trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::const_iterator &gt; <b>__gnu_pbds::trie_prefix_search_node_update</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::prefix_range (key_const_reference r_key) const</h3>
<p>Finds the const iterator range corresponding to all values whose prefixes match r_key.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
