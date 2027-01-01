---
title: "__gnu_pbds::basic_hash_table(3)"
name: "__gnu_pbds-basic_hash_table"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-basic_hash_table/"
description: "__gnu_pbds::basic_hash_table< Key, Mapped, Hash_Fn, Eq_Fn, Resize_Policy, Store_Hash, Tag, Policy_Tl, _Alloc >"
---

<p>__gnu_pbds::basic_hash_table&lt; Key, Mapped, Hash_Fn, Eq_Fn, Resize_Policy, Store_Hash, Tag, Policy_Tl, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assoc_container.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::cc_hash_table&lt; Key, Mapped, Hash_Fn, Eq_Fn, Comb_Hash_Fn, Resize_Policy, Store_Hash, _Alloc &gt;, and __gnu_pbds::gp_hash_table&lt; Key, Mapped, Hash_Fn, Eq_Fn, Comb_Probe_Fn, Probe_Fn, Resize_Policy, Store_Hash, _Alloc &gt;.</p><h3>Protected Member Functions</h3><pre><code>basic_hash_table (const basic_hash_table &amp;other)
template&lt;typename T0&gt; basic_hash_table (T0 t0)
template&lt;typename T0, typename T1&gt; basic_hash_table (T0 t0, T1 t1)
template&lt;typename T0, typename T1, typename T2&gt; basic_hash_table (T0 t0, T1 t1, T2 t2)
template&lt;typename T0, typename T1, typename T2, typename T3&gt; basic_hash_table (T0 t0, T1 t1, T2 t2, T3 t3)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4&gt; basic_hash_table (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4, typename T5&gt; basic_hash_table (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4, T5 t5)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6&gt; basic_hash_table (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4, T5 t5, T6 t6)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7&gt; basic_hash_table (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4, T5 t5, T6 t6, T7 t7)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7, typename T8&gt; basic_hash_table (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4, T5 t5, T6 t6, T7 t7, T8 t8)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename Resize_Policy, bool Store_Hash, typename Tag, typename Policy_Tl, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::basic_hash_table&lt; Key, Mapped, Hash_Fn, Eq_Fn, Resize_Policy, Store_Hash, Tag, Policy_Tl, _Alloc &gt;&quot;A hashed container abstraction.</p>

<p><b>Template Parameters</b></p>
<p><i>Key</i> Key type.
<br/>
<i>Mapped</i> Map type.
<br/>
<i>Hash_Fn</i> Hashing functor.
<br/>
<i>Eq_Fn</i> Equal functor.
<br/>
<i>Resize_Policy</i> Resizes hash.
<br/>
<i>Store_Hash</i> Indicates whether the hash value will be stored along with each key.
<br/>
<i>Tag</i> Instantiating data structure type, see container_tag.
<br/>
<i>Policy_TL</i> Policy typelist.
<br/>
<i>_Alloc</i> Allocator type.</p>
<p>Base is dispatched at compile time via Tag, from the following choices: cc_hash_tag, gp_hash_tag, and descendants of basic_hash_tag.</p>

<p>Base choices are: detail::cc_ht_map, detail::gp_ht_map</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
