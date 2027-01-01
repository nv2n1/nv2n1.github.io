---
title: "__gnu_pbds::detail::gp_ht_map(3)"
name: "__gnu_pbds-detail-gp_ht_map"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-gp_ht_map/"
description: "__gnu_pbds::detail::gp_ht_map< Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy >"
---

<p>__gnu_pbds::detail::gp_ht_map&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gp_ht_map_.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::hash_eq_fn&lt; Key, Eq_Fn, _Alloc, Store_Hash &gt;, , and __gnu_pbds::detail::ranged_probe_fn&lt; Key, Hash_Fn, _Alloc, Comb_Probe_Fn, Probe_Fn, Store_Hash &gt;.</p><h3>Public Types</h3><pre><code>enum { store_hash }
Value stores hash, true or false. typedef _Alloc allocator_type
typedef Comb_Probe_Fn comb_probe_fn
typedef const_iterator_ const_iterator
typedef traits_base::const_pointer const_pointer
typedef traits_base::const_reference const_reference
typedef _Alloc::difference_type difference_type
typedef Eq_Fn eq_fn
typedef Hash_Fn hash_fn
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
typedef Probe_Fn probe_fn
typedef traits_base::reference reference
typedef Resize_Policy resize_policy
typedef _Alloc::size_type size_type
typedef integral_constant&lt; int, Store_Hash &gt; store_extra
typedef stored_data&lt; value_type, size_type, Store_Hash &gt; stored_data_type
typedef traits_base::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>gp_ht_map (const gp_ht_map&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt; &amp;)
gp_ht_map (const Hash_Fn &amp;)
gp_ht_map (const Hash_Fn &amp;, const Eq_Fn &amp;)
gp_ht_map (const Hash_Fn &amp;, const Eq_Fn &amp;, const Comb_Probe_Fn &amp;)
gp_ht_map (const Hash_Fn &amp;, const Eq_Fn &amp;, const Comb_Probe_Fn &amp;, const Probe_Fn &amp;)
gp_ht_map (const Hash_Fn &amp;, const Eq_Fn &amp;, const Comb_Probe_Fn &amp;, const Probe_Fn &amp;, const Resize_Policy &amp;)
iterator begin ()
const_iterator begin () const
void clear ()
template&lt;typename It&gt; void copy_from_range (It, It)
bool empty () const
True if size() == 0. iterator end ()
const_iterator end () const
bool erase (key_const_reference)
template&lt;typename Pred&gt; size_type erase_if (Pred)
point_iterator find (key_const_reference)
point_const_iterator find (key_const_reference) const
point_iterator find_end ()
point_const_iterator find_end () const
Comb_Probe_Fn &amp; get_comb_probe_fn ()
Return current comb_probe_fn. const Comb_Probe_Fn &amp; get_comb_probe_fn () const
Return current const comb_probe_fn. Eq_Fn &amp; get_eq_fn ()
Return current eq_fn. const Eq_Fn &amp; get_eq_fn () const
Return current const eq_fn. Hash_Fn &amp; get_hash_fn ()
Return current hash_fn. const Hash_Fn &amp; get_hash_fn () const
Return current const hash_fn. Probe_Fn &amp; get_probe_fn ()
Return current probe_fn. const Probe_Fn &amp; get_probe_fn () const
Return current const probe_fn. Resize_Policy &amp; get_resize_policy ()
Return current resize_policy. const Resize_Policy &amp; get_resize_policy () const
Return current const resize_policy. std::pair&lt; point_iterator, bool &gt; insert (const_reference r_val)
size_type max_size () const
mapped_reference operator[] (key_const_reference r_key)
size_type size () const
void swap (gp_ht_map&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt; &amp;)</code></pre><h3>Public Attributes</h3><p>no_throw_indicator m_no_throw_copies_indicator store_extra m_store_extra_indicator</p><h3>Friends</h3><p>class const_iterator_ class iterator_</p><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt;</h3>
<p>class __gnu_pbds::detail::gp_ht_map&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;&quot;A general-probing hash-based container.</p>

<p><b>Template Parameters</b></p>
<p><i>Key</i> Key type.
<br/>
<i>Mapped</i> Map type.
<br/>
<i>Hash_Fn</i> Hashing functor. Default is __gnu_cxx::hash.
<br/>
<i>Eq_Fn</i> Equal functor. Default std::equal_to&lt;Key&gt;
<br/>
<i>_Alloc</i> Allocator type.
<br/>
<i>Store_Hash</i> If key type stores extra metadata. Defaults to false.
<br/>
<i>Comb_Probe_Fn</i> Combining probe functor. If Hash_Fn is not null_type, then this is the ranged-probe functor; otherwise, this is the range-hashing functor. XXX See Design::Hash-Based Containers::Hash Policies. Default direct_mask_range_hashing.
<br/>
<i>Probe_Fn</i> Probe functor. Defaults to linear_probe_fn, also quadratic_probe_fn.
<br/>
<i>Resize_Policy</i> Resizes hash. Defaults to hash_standard_resize_policy, using hash_exponential_size_policy and hash_load_check_resize_trigger.</p>
<p>Bases are: detail::hash_eq_fn, Resize_Policy, detail::ranged_probe_fn, detail::types_traits. (Optional: detail::debug_map_base.)</p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; anonymous enum</h3>
<p>Value stores hash, true or false.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; bool <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::empty () const [inline], [nodiscard]</h3>
<p>True if size() == 0.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; Comb_Probe_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_comb_probe_fn ()</h3>
<p>Return current comb_probe_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; const Comb_Probe_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_comb_probe_fn () const</h3>
<p>Return current const comb_probe_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; Eq_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_eq_fn ()</h3>
<p>Return current eq_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; const Eq_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_eq_fn () const</h3>
<p>Return current const eq_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; Hash_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_hash_fn ()</h3>
<p>Return current hash_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; const Hash_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_hash_fn () const</h3>
<p>Return current const hash_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; Probe_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_probe_fn ()</h3>
<p>Return current probe_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; const Probe_Fn &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_probe_fn () const</h3>
<p>Return current const probe_fn.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; Resize_Policy &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_resize_policy ()</h3>
<p>Return current resize_policy.</p> <h3>template&lt;typename Key, typename Mapped, typename Hash_Fn, typename Eq_Fn, typename _Alloc, bool Store_Hash, typename Comb_Probe_Fn, typename Probe_Fn, typename Resize_Policy&gt; const Resize_Policy &amp; <b>__gnu_pbds::detail::gp_ht_map</b>&lt; Key, Mapped, Hash_Fn, Eq_Fn, _Alloc, Store_Hash, Comb_Probe_Fn, Probe_Fn, Resize_Policy &gt;::get_resize_policy () const</h3>
<p>Return current const resize_policy.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
