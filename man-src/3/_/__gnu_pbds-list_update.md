---
title: "__gnu_pbds::list_update(3)"
name: "__gnu_pbds-list_update"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-list_update/"
description: "__gnu_pbds::list_update< Key, Mapped, Eq_Fn, Update_Policy, _Alloc >"
---

<p>__gnu_pbds::list_update&lt; Key, Mapped, Eq_Fn, Update_Policy, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assoc_container.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef list_update_tag container_category
typedef Eq_Fn eq_fn
typedef Update_Policy update_policy</code></pre><h3>Public Member Functions</h3><pre><code>list_update (const list_update &amp;other)
template&lt;typename It&gt; list_update (It first, It last)
Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object. list_update &amp; operator= (const list_update &amp;other)
void swap (list_update &amp;other)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, class Eq_Fn = typename detail::default_eq_fn&lt;Key&gt;::type, class Update_Policy = detail::default_update_policy::type, class _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>class __gnu_pbds::list_update&lt; Key, Mapped, Eq_Fn, Update_Policy, _Alloc &gt;&quot;A list-update based associative container.</p>

<p><b>Template Parameters</b></p>
<p><i>Key</i> Key type.
<br/>
<i>Mapped</i> Map type.
<br/>
<i>Eq_Fn</i> Equal functor.
<br/>
<i>Update_Policy</i> Update policy, determines when an element will be moved to the front of the list.
<br/>
<i>_Alloc</i> Allocator type.</p>
<p>Base is detail::lu_map.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Key, typename Mapped, class Eq_Fn = typename detail::default_eq_fn&lt;Key&gt;::type, class Update_Policy = detail::default_update_policy::type, class _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::list_update</b>&lt; Key, Mapped, Eq_Fn, Update_Policy, _Alloc &gt;::list_update (It first, It last) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
