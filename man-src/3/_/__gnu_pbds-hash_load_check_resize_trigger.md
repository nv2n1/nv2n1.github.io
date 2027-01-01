---
title: "__gnu_pbds::hash_load_check_resize_trigger(3)"
name: "__gnu_pbds-hash_load_check_resize_trigger"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-hash_load_check_resize_trigger/"
description: "__gnu_pbds::hash_load_check_resize_trigger< External_Load_Access, Size_Type > – A resize trigger policy based on a load check. It keeps the load factor between some load factors load_min and load_max."
---

<p>__gnu_pbds::hash_load_check_resize_trigger&lt; External_Load_Access, Size_Type &gt; – A resize trigger policy based on a load check. It keeps the load factor between some load factors load_min and load_max.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::hash_load_check_resize_trigger_size_base&lt; std::size_t, false &gt;.</p><p>Inherited by __gnu_pbds::hash_standard_resize_policy&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;.</p><h3>Public Types</h3><pre><code>enum { external_load_access }
typedef Size_Type size_type</code></pre><h3>Public Member Functions</h3><pre><code>hash_load_check_resize_trigger (float load_min=0.125, float load_max=0.5)
Default constructor, or constructor taking load_min and load_max load factors between which this policy will keep the actual load. std::pair&lt; float, float &gt; get_loads () const
Returns a pair of the minimal and maximal loads, respectively. void set_loads (std::pair&lt; float, float &gt; load_pair)
Sets the loads through a pair of the minimal and maximal loads, respectively. void swap (hash_load_check_resize_trigger &amp;other)</code></pre><h3>Protected Member Functions</h3><p>bool is_grow_needed (size_type size, size_type num_entries) const bool is_resize_needed () const void notify_cleared () Notifies the table was cleared. void notify_erase_search_collision () void notify_erase_search_end () void notify_erase_search_start () void notify_erased (size_type num_entries) void notify_externally_resized (size_type new_size) void notify_find_search_collision () void notify_find_search_end () void notify_find_search_start () void notify_insert_search_collision () void notify_insert_search_end () void notify_insert_search_start () void notify_inserted (size_type num_entries) Notifies an element was inserted. The total number of entries in the table is num_entries. void notify_resized (size_type new_size) Notifies the table was resized as a result of this object's signifying that a resize is needed.</p><h2>Detailed Description</h2> <h3>template&lt;bool External_Load_Access = false, typename Size_Type = std::size_t&gt;</h3>
<p>class __gnu_pbds::hash_load_check_resize_trigger&lt; External_Load_Access, Size_Type &gt;&quot;A resize trigger policy based on a load check. It keeps the load factor between some load factors load_min and load_max.</p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;bool External_Load_Access = false, typename Size_Type = std::size_t&gt; anonymous enum</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>external_load_access </i></b></dt> 
<dd>Specifies whether the load factor can be accessed externally. The two options have different trade-offs in terms of flexibility, genericity, and encapsulation.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::hash_load_check_resize_trigger (float load_min = 0.125, float load_max = 0.5)</h3>
<p>Default constructor, or constructor taking load_min and load_max load factors between which this policy will keep the actual load.</p> <h2>Member Function Documentation</h2> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; <b>std::pair</b>&lt; float, float &gt; <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::get_loads () const [inline]</h3>
<p>Returns a pair of the minimal and maximal loads, respectively.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_cleared () [protected]</h3>
<p>Notifies the table was cleared.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_inserted (size_type num_entries) [inline], [protected]</h3>
<p>Notifies an element was inserted. The total number of entries in the table is num_entries.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_resized (size_type new_size) [protected]</h3>
<p>Notifies the table was resized as a result of this object's signifying that a resize is needed.</p>
<p>References <b>notify_resized()</b>.</p>
<p>Referenced by <b>notify_resized()</b>.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::hash_load_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::set_loads (<b>std::pair</b>&lt; float, float &gt; load_pair)</h3>
<p>Sets the loads through a pair of the minimal and maximal loads, respectively.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
