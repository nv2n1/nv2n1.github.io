---
title: "__gnu_pbds::detail::types_traits(3)"
name: "__gnu_pbds-detail-types_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-types_traits/"
description: "__gnu_pbds::detail::types_traits< Key, Mapped, _Alloc, Store_Hash > – Traits for abstract types."
---

<p>__gnu_pbds::detail::types_traits&lt; Key, Mapped, _Alloc, Store_Hash &gt; – Traits for abstract types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;types_traits.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::maybe_null_type&lt; Key, Mapped, _Alloc, Store_Hash &gt;.</p><p>Inherited by __gnu_pbds::detail::cc_ht_map&lt; Key, Mapped, at0t, at1t, _Alloc, at3t::value, at4t, at2t &gt;, __gnu_pbds::detail::gp_ht_map&lt; Key, Mapped, at0t, at1t, _Alloc, at3t::value, at4t, at5t, at2t &gt;, __gnu_pbds::detail::cc_ht_map&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Hash_Fn, Resize_Policy &gt;, and __gnu_pbds::detail::gp_ht_map&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;.</p><h3>Public Types</h3><pre><code>typedef std::pair&lt; size_type, size_type &gt; comp_hash
typedef __rebind_va::const_pointer const_pointer
typedef __rebind_va::const_reference const_reference
typedef __rebind_ka::const_pointer key_const_pointer
typedef __rebind_ka::const_reference key_const_reference
typedef __rebind_ka::pointer key_pointer
typedef __rebind_ka::reference key_reference
typedef Key key_type
typedef __rebind_ma::const_pointer mapped_const_pointer
typedef __rebind_ma::const_reference mapped_const_reference
typedef __rebind_ma::pointer mapped_pointer
typedef __rebind_ma::reference mapped_reference
typedef Mapped mapped_type
typedef __nothrowcopy::indicator no_throw_indicator
typedef __rebind_va::pointer pointer
typedef __rebind_va::reference reference
typedef _Alloc::size_type size_type
typedef integral_constant&lt; int, Store_Hash &gt; store_extra
typedef stored_data&lt; value_type, size_type, Store_Hash &gt; stored_data_type
typedef select_value_type&lt; Key, Mapped &gt;::type value_type</code></pre><h3>Public Attributes</h3><p>no_throw_indicator m_no_throw_copies_indicator store_extra m_store_extra_indicator</p><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename _Alloc, bool Store_Hash&gt;</h3>
<p>struct __gnu_pbds::detail::types_traits&lt; Key, Mapped, _Alloc, Store_Hash &gt;&quot;Traits for abstract types.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
