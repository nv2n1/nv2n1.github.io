---
title: "__gnu_pbds::detail::trie_policy_base(3)"
name: "__gnu_pbds-detail-trie_policy_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-trie_policy_base/"
description: "__gnu_pbds::detail::trie_policy_base< Node_CItr, Node_Itr, _ATraits, _Alloc > – Base class for trie policies."
---

<p>__gnu_pbds::detail::trie_policy_base&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt; – Base class for trie policies.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trie_policy_base.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::branch_policy&lt; Node_CItr, Node_Itr, _Alloc &gt;.</p><p>Inherited by __gnu_pbds::trie_order_statistics_node_update&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt; [private], and __gnu_pbds::trie_prefix_search_node_update&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt; [private].</p><h3>Public Types</h3><pre><code>typedef _ATraits access_traits
typedef _Alloc allocator_type
typedef node_const_iterator::value_type const_iterator
typedef node_iterator::value_type iterator
typedef base_type::key_const_reference key_const_reference
typedef base_type::key_type key_type
typedef null_type metadata_type
typedef Node_CItr node_const_iterator
typedef Node_Itr node_iterator
typedef allocator_type::size_type size_type</code></pre><h3>Protected Types</h3><pre><code>typedef rebind_v::const_pointer const_pointer
typedef rebind_v::const_reference const_reference
typedef Node_Itr::value_type it_type
typedef remove_const&lt; key_type &gt;::type rckey_type
typedef remove_const&lt; value_type &gt;::type rcvalue_type
typedef rebind_traits&lt; _Alloc, rckey_type &gt; rebind_k
typedef rebind_traits&lt; _Alloc, rcvalue_type &gt; rebind_v
typedef rebind_v::reference reference
typedef std::iterator_traits&lt; it_type &gt;::value_type value_type</code></pre><h3>Protected Member Functions</h3><p>virtual const_iterator end () const =0 virtual iterator end ()=0 it_type end_iterator () const virtual const access_traits &amp; get_access_traits () const =0 virtual node_const_iterator node_begin () const =0 virtual node_iterator node_begin ()=0 virtual node_const_iterator node_end () const =0 virtual node_iterator node_end ()=0</p><h3>Static Protected Member Functions</h3><pre><code>static size_type common_prefix_len (node_iterator, e_const_iterator, e_const_iterator, const access_traits &amp;)
static key_const_reference extract_key (const_reference r_val)
static iterator leftmost_it (node_iterator)
static bool less (e_const_iterator, e_const_iterator, e_const_iterator, e_const_iterator, const access_traits &amp;)
static iterator rightmost_it (node_iterator)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::trie_policy_base&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;&quot;Base class for trie policies.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _ATraits, typename _Alloc&gt; virtual iterator <b>__gnu_pbds::detail::trie_policy_base</b>&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;::end () [protected], [pure virtual]</h3>
<p>Implements <b>__gnu_pbds::detail::branch_policy&lt; Node_CItr, Node_Itr, _Alloc &gt;</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
