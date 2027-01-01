---
title: "__gnu_pbds::detail::cond_dealtor(3)"
name: "__gnu_pbds-detail-cond_dealtor"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-cond_dealtor/"
description: "__gnu_pbds::detail::cond_dealtor< Entry, _Alloc > – Conditional deallocate constructor argument."
---

<p>__gnu_pbds::detail::cond_dealtor&lt; Entry, _Alloc &gt; – Conditional deallocate constructor argument.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cond_key_dtor_entry_dealtor.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef HT_Map::entry entry
typedef HT_Map::entry_allocator entry_allocator
typedef alloc_traits::allocator_type entry_allocator
typedef alloc_traits::pointer entry_pointer
typedef HT_Map::key_type key_type</code></pre><h3>Public Member Functions</h3><pre><code>cond_dealtor (entry_allocator *p_a, entry *p_e)
cond_dealtor (entry_pointer p_e)
void set_key_destruct ()
void set_no_action ()
void set_no_action_destructor ()</code></pre><h3>Protected Attributes</h3><p>bool m_key_destruct entry_allocator *const m_p_a entry *const m_p_e</p><h2>Detailed Description</h2> <h3>template&lt;typename Entry, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::cond_dealtor&lt; Entry, _Alloc &gt;&quot;Conditional deallocate constructor argument.</p>
<p>Conditional dey destructor, cc_hash.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
