---
title: "__gnu_pbds::trie(3)"
name: "__gnu_pbds-trie"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-trie/"
description: "__gnu_pbds::trie< Key, Mapped, _ATraits, Tag, Node_Update, _Alloc >"
---

<p>__gnu_pbds::trie&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assoc_container.hpp&gt;</code></pre><p>Inherits __gnu_pbds::basic_branch&lt; Key, Mapped, Tag, Node_Update, Policy_Tl, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _ATraits access_traits
Element access traits type. typedef Node_Update node_update</code></pre><h3>Public Member Functions</h3><pre><code>trie (const access_traits &amp;t)
Constructor taking some policy objects. r_access_traits will be copied by the _ATraits object of the container object. trie (const trie &amp;other)
template&lt;typename It&gt; trie (It first, It last)
Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object. template&lt;typename It&gt; trie (It first, It last, const access_traits &amp;t)
Constructor taking __iterators to a range of value_types and some policy objects. The value_types between first_it and last_it will be inserted into the container object. trie &amp; operator= (const trie &amp;other)
void swap (trie &amp;other)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename _ATraits = typename detail::default_trie_access_traits&lt;Key&gt;::type, typename Tag = pat_trie_tag, template&lt; typename Node_CItr, typename Node_Itr, typename _ATraits_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>class __gnu_pbds::trie&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;&quot;A trie-based container.</p>

<p><b>Template Parameters</b></p>
<p><i>Key</i> Key type.
<br/>
<i>Mapped</i> Map type.
<br/>
<i>_ATraits</i> Element access traits.
<br/>
<i>Tag</i> Instantiating data structure type, see container_tag.
<br/>
<i>Node_Update</i> Updates trie internal-nodes, restores invariants when invalidated. XXX See design::tree-based-containersnode invariants.
<br/>
<i>_Alloc</i> Allocator type.</p>
<p>Base tag choice is pat_trie_tag.</p>

<p>Base is basic_branch.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename _ATraits = typename detail::default_trie_access_traits&lt;Key&gt;::type, typename Tag = pat_trie_tag, template&lt; typename Node_CItr, typename Node_Itr, typename _ATraits_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; typedef _ATraits <b>__gnu_pbds::trie</b>&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;::access_traits</h3>
<p>Element access traits type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename _ATraits = typename detail::default_trie_access_traits&lt;Key&gt;::type, typename Tag = pat_trie_tag, template&lt; typename Node_CItr, typename Node_Itr, typename _ATraits_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; <b>__gnu_pbds::trie</b>&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;::trie (const <b>access_traits</b> &amp; t) [inline]</h3>
<p>Constructor taking some policy objects. r_access_traits will be copied by the _ATraits object of the container object.</p> <h3>template&lt;typename Key, typename Mapped, typename _ATraits = typename detail::default_trie_access_traits&lt;Key&gt;::type, typename Tag = pat_trie_tag, template&lt; typename Node_CItr, typename Node_Itr, typename _ATraits_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::trie</b>&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;::trie (It first, It last) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object.</p> <h3>template&lt;typename Key, typename Mapped, typename _ATraits = typename detail::default_trie_access_traits&lt;Key&gt;::type, typename Tag = pat_trie_tag, template&lt; typename Node_CItr, typename Node_Itr, typename _ATraits_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::trie</b>&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;::trie (It first, It last, const <b>access_traits</b> &amp; t) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types and some policy objects. The value_types between first_it and last_it will be inserted into the container object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
