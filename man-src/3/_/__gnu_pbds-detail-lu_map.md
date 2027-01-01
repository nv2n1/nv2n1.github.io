---
title: "__gnu_pbds::detail::lu_map(3)"
name: "__gnu_pbds-detail-lu_map"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-lu_map/"
description: "__gnu_pbds::detail::lu_map< Key, Mapped, Eq_Fn, _Alloc, Update_Policy > – list-based (with updates) associative container. Skip to the lu, my darling."
---

<p>__gnu_pbds::detail::lu_map&lt; Key, Mapped, Eq_Fn, _Alloc, Update_Policy &gt; – list-based (with updates) associative container. Skip to the lu, my darling.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lu_map_.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::types_traits&lt; Key, Mapped, _Alloc, false &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef std::pair&lt; size_type, size_type &gt; comp_hash
typedef const_iterator_ const_iterator
typedef traits_base::const_pointer const_pointer
typedef traits_base::const_reference const_reference
typedef _Alloc::difference_type difference_type
typedef Eq_Fn eq_fn
typedef iterator_ iterator
typedef traits_base::key_const_pointer key_const_pointer
typedef traits_base::key_const_reference key_const_reference
typedef traits_base::key_pointer key_pointer
typedef traits_base::key_reference key_reference
typedef traits_base::key_type key_type
typedef traits_base::mapped_const_pointer mapped_const_pointer
typedef traits_base::mapped_const_reference mapped_const_reference
typedef traits_base::mapped_pointer mapped_pointer
typedef traits_base::mapped_reference mapped_reference
typedef traits_base::mapped_type mapped_type
typedef __nothrowcopy::indicator no_throw_indicator
typedef point_const_iterator_ point_const_iterator
typedef point_iterator_ point_iterator
typedef traits_base::pointer pointer
typedef traits_base::reference reference
typedef _Alloc::size_type size_type
typedef integral_constant&lt; int, Store_Hash &gt; store_extra
typedef stored_data&lt; value_type, size_type, Store_Hash &gt; stored_data_type
typedef Update_Policy::metadata_type update_metadata
typedef Update_Policy update_policy
typedef traits_base::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>lu_map (const lu_map&lt; Key, Mapped, Eq_Fn, _Alloc, Update_Policy &gt; &amp;)
template&lt;typename It&gt; lu_map (It, It)
iterator begin ()
const_iterator begin () const
void clear ()
bool empty () const
iterator end ()
const_iterator end () const
bool erase (key_const_reference)
template&lt;typename Pred&gt; size_type erase_if (Pred)
point_iterator find (key_const_reference r_key)
point_const_iterator find (key_const_reference r_key) const
std::pair&lt; point_iterator, bool &gt; insert (const_reference)
size_type max_size () const
mapped_reference operator[] (key_const_reference r_key)
size_type size () const
void swap (lu_map&lt; Key, Mapped, Eq_Fn, _Alloc, Update_Policy &gt; &amp;)</code></pre><h3>Public Attributes</h3><p>no_throw_indicator m_no_throw_copies_indicator store_extra m_store_extra_indicator</p><h3>Protected Member Functions</h3><pre><code>template&lt;typename It&gt; void copy_from_range (It, It)</code></pre><h3>Friends</h3><p>class const_iterator_ class iterator_</p><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Eq_Fn, typename _Alloc, typename Update_Policy&gt;</h3>
<p>class __gnu_pbds::detail::lu_map&lt; Key, Mapped, Eq_Fn, _Alloc, Update_Policy &gt;&quot;list-based (with updates) associative container. Skip to the lu, my darling.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
