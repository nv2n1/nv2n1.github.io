---
title: "__gnu_pbds::detail::branch_policy(3)"
name: "__gnu_pbds-detail-branch_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-branch_policy/"
description: "__gnu_pbds::detail::branch_policy< Node_CItr, Node_Itr, _Alloc > – Primary template, base class for branch structure policies."
---

<p>__gnu_pbds::detail::branch_policy&lt; Node_CItr, Node_Itr, _Alloc &gt; – Primary template, base class for branch structure policies.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;branch_policy.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::trie_policy_base&lt; Node_CItr, Node_Itr, _ATraits, _Alloc &gt;, and __gnu_pbds::tree_order_statistics_node_update&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt; [private].</p><h3>Protected Types</h3><pre><code>typedef rebind_v::const_pointer const_pointer
typedef rebind_v::const_reference const_reference
typedef Node_Itr::value_type it_type
typedef rebind_k::const_reference key_const_reference
typedef value_type::first_type key_type
typedef remove_const&lt; key_type &gt;::type rckey_type
typedef remove_const&lt; value_type &gt;::type rcvalue_type
typedef rebind_traits&lt; _Alloc, rckey_type &gt; rebind_k
typedef rebind_traits&lt; _Alloc, rcvalue_type &gt; rebind_v
typedef rebind_v::reference reference
typedef std::iterator_traits&lt; it_type &gt;::value_type value_type</code></pre><h3>Protected Member Functions</h3><p>virtual it_type end ()=0 it_type end_iterator () const</p><h3>Static Protected Member Functions</h3><pre><code>static key_const_reference extract_key (const_reference r_val)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename _Alloc&gt;</h3>
<p>struct __gnu_pbds::detail::branch_policy&lt; Node_CItr, Node_Itr, _Alloc &gt;&quot;Primary template, base class for branch structure policies.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
