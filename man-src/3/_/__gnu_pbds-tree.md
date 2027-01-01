---
title: "__gnu_pbds::tree(3)"
name: "__gnu_pbds-tree"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-tree/"
description: "__gnu_pbds::tree< Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc >"
---

<p>__gnu_pbds::tree&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assoc_container.hpp&gt;</code></pre><p>Inherits __gnu_pbds::basic_branch&lt; Key, Mapped, Tag, Node_Update, Policy_Tl, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef Cmp_Fn cmp_fn
Comparison functor type. typedef Node_Update node_update</code></pre><h3>Public Member Functions</h3><pre><code>tree (const cmp_fn &amp;c)
Constructor taking some policy objects. r_cmp_fn will be copied by the Cmp_Fn object of the container object. tree (const tree &amp;other)
template&lt;typename It&gt; tree (It first, It last)
Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object. template&lt;typename It&gt; tree (It first, It last, const cmp_fn &amp;c)
Constructor taking __iterators to a range of value_types and some policy objects The value_types between first_it and last_it will be inserted into the container object. r_cmp_fn will be copied by the cmp_fn object of the container object. tree &amp; operator= (const tree &amp;other)
void swap (tree &amp;other)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn = std::less&lt;Key&gt;, typename Tag = rb_tree_tag, template&lt; typename Node_CItr, typename Node_Itr, typename Cmp_Fn_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>class __gnu_pbds::tree&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;&quot;A tree-based container.</p>

<p><b>Template Parameters</b></p>
<p><i>Key</i> Key type.
<br/>
<i>Mapped</i> Map type.
<br/>
<i>Cmp_Fn</i> Comparison functor.
<br/>
<i>Tag</i> Instantiating data structure type, see container_tag.
<br/>
<i>Node_Update</i> Updates tree internal-nodes, restores invariants when invalidated. XXX See design::tree-based-containersnode invariants.
<br/>
<i>_Alloc</i> Allocator type.</p>
<p>Base tag choices are: ov_tree_tag, rb_tree_tag, splay_tree_tag.</p>

<p>Base is basic_branch.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn = std::less&lt;Key&gt;, typename Tag = rb_tree_tag, template&lt; typename Node_CItr, typename Node_Itr, typename Cmp_Fn_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; typedef Cmp_Fn <b>__gnu_pbds::tree</b>&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;::cmp_fn</h3>
<p>Comparison functor type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn = std::less&lt;Key&gt;, typename Tag = rb_tree_tag, template&lt; typename Node_CItr, typename Node_Itr, typename Cmp_Fn_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; <b>__gnu_pbds::tree</b>&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;::tree (const <b>cmp_fn</b> &amp; c) [inline]</h3>
<p>Constructor taking some policy objects. r_cmp_fn will be copied by the Cmp_Fn object of the container object.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn = std::less&lt;Key&gt;, typename Tag = rb_tree_tag, template&lt; typename Node_CItr, typename Node_Itr, typename Cmp_Fn_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::tree</b>&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;::tree (It first, It last) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn = std::less&lt;Key&gt;, typename Tag = rb_tree_tag, template&lt; typename Node_CItr, typename Node_Itr, typename Cmp_Fn_, typename _Alloc_ &gt; class Node_Update = null_node_update, typename _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::tree</b>&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;::tree (It first, It last, const <b>cmp_fn</b> &amp; c) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types and some policy objects The value_types between first_it and last_it will be inserted into the container object. r_cmp_fn will be copied by the cmp_fn object of the container object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
