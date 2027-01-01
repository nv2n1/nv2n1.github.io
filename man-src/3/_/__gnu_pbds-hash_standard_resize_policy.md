---
title: "__gnu_pbds::hash_standard_resize_policy(3)"
name: "__gnu_pbds-hash_standard_resize_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-hash_standard_resize_policy/"
description: "__gnu_pbds::hash_standard_resize_policy< Size_Policy, Trigger_Policy, External_Size_Access, Size_Type > – A resize policy which delegates operations to size and trigger policies."
---

<p>__gnu_pbds::hash_standard_resize_policy&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt; – A resize policy which delegates operations to size and trigger policies.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><p>Inherits __gnu_pbds::hash_exponential_size_policy&lt; Size_Type &gt;, and __gnu_pbds::hash_load_check_resize_trigger&lt; External_Load_Access, Size_Type &gt;.</p><h3>Public Types</h3><pre><code>enum { external_load_access }
enum { external_size_access }
typedef Size_Policy size_policy
typedef Size_Type size_type
typedef Trigger_Policy trigger_policy</code></pre><h3>Public Member Functions</h3><pre><code>hash_standard_resize_policy ()
Default constructor. hash_standard_resize_policy (const Size_Policy &amp;r_size_policy)
constructor taking some policies r_size_policy will be copied by the Size_Policy object of this object. hash_standard_resize_policy (const Size_Policy &amp;r_size_policy, const Trigger_Policy &amp;r_trigger_policy)
constructor taking some policies. r_size_policy will be copied by the Size_Policy object of this object. r_trigger_policy will be copied by the Trigger_Policy object of this object. size_type get_actual_size () const
Returns the actual size of the container. std::pair&lt; float, float &gt; get_loads () const
Returns a pair of the minimal and maximal loads, respectively. Size_Policy &amp; get_size_policy ()
Access to the Size_Policy object used. const Size_Policy &amp; get_size_policy () const
Const access to the Size_Policy object used. Trigger_Policy &amp; get_trigger_policy ()
Access to the Trigger_Policy object used. const Trigger_Policy &amp; get_trigger_policy () const
Access to the Trigger_Policy object used. void resize (size_type suggested_new_size)
Resizes the container to suggested_new_size, a suggested size (the actual size will be determined by the Size_Policy object). void set_loads (std::pair&lt; float, float &gt; load_pair)
Sets the loads through a pair of the minimal and maximal loads, respectively. void swap (hash_exponential_size_policy&lt; Size_Type &gt; &amp;other)
void swap (hash_load_check_resize_trigger &amp;other)
void swap (hash_standard_resize_policy&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt; &amp;other)</code></pre><h3>Protected Member Functions</h3><pre><code>size_type get_nearest_larger_size (size_type size) const
size_type get_nearest_smaller_size (size_type size) const
size_type get_new_size (size_type size, size_type num_used_e) const
Queries what the new size should be, when the container is resized naturally. The current __size of the container is size, and the number of used entries within the container is num_used_e. bool is_grow_needed (size_type size, size_type num_entries) const
bool is_resize_needed () const
void notify_cleared ()
void notify_erase_search_collision ()
void notify_erase_search_end ()
void notify_erase_search_start ()
void notify_erased (size_type num_e)
void notify_externally_resized (size_type new_size)
void notify_find_search_collision ()
void notify_find_search_end ()
void notify_find_search_start ()
void notify_insert_search_collision ()
void notify_insert_search_end ()
void notify_insert_search_start ()
void notify_inserted (size_type num_e)
void notify_resized (size_type new_size)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Size_Policy = hash_exponential_size_policy&lt;&gt;, typename Trigger_Policy = hash_load_check_resize_trigger&lt;&gt;, bool External_Size_Access = false, typename Size_Type = std::size_t&gt;</h3>
<p>class __gnu_pbds::hash_standard_resize_policy&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;&quot;A resize policy which delegates operations to size and trigger policies.</p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;bool External_Load_Access = false, typename Size_Type = std::size_t&gt; anonymous enum [inherited]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>external_load_access </i></b></dt> 
<dd>Specifies whether the load factor can be accessed externally. The two options have different trade-offs in terms of flexibility, genericity, and encapsulation.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::hash_standard_resize_policy ()</h3>
<p>Default constructor.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::hash_standard_resize_policy (const Size_Policy &amp; r_size_policy)</h3>
<p>constructor taking some policies r_size_policy will be copied by the Size_Policy object of this object.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::hash_standard_resize_policy (const Size_Policy &amp; r_size_policy, const Trigger_Policy &amp; r_trigger_policy)</h3>
<p>constructor taking some policies. r_size_policy will be copied by the Size_Policy object of this object. r_trigger_policy will be copied by the Trigger_Policy object of this object.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; <b>hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::size_type <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::get_actual_size () const [inline]</h3>
<p>Returns the actual size of the container.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; <b>std::pair</b>&lt; float, float &gt; <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::get_loads () const [inline], [inherited]</h3>
<p>Returns a pair of the minimal and maximal loads, respectively.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; <b>hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::size_type <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::get_new_size (size_type size, size_type num_used_e) const [protected]</h3>
<p>Queries what the new size should be, when the container is resized naturally. The current __size of the container is size, and the number of used entries within the container is num_used_e.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; Size_Policy &amp; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::get_size_policy ()</h3>
<p>Access to the Size_Policy object used.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; const Size_Policy &amp; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::get_size_policy () const</h3>
<p>Const access to the Size_Policy object used.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; Trigger_Policy &amp; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::get_trigger_policy ()</h3>
<p>Access to the Trigger_Policy object used.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; const Trigger_Policy &amp; <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::get_trigger_policy () const</h3>
<p>Access to the Trigger_Policy object used.</p> <h3>template&lt;typename Size_Policy, typename Trigger_Policy, bool External_Size_Access, typename Size_Type&gt; void <b>__gnu_pbds::hash_standard_resize_policy</b>&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;::resize (size_type suggested_new_size)</h3>
<p>Resizes the container to suggested_new_size, a suggested size (the actual size will be determined by the Size_Policy object).</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::set_loads (<b>std::pair</b>&lt; float, float &gt; load_pair) [inherited]</h3>
<p>Sets the loads through a pair of the minimal and maximal loads, respectively.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
