---
title: "__gnu_pbds::cc_hash_max_collision_check_resize_trigger(3)"
name: "__gnu_pbds-cc_hash_max_collision_check_resize_trigger"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-cc_hash_max_collision_check_resize_trigger/"
description: "__gnu_pbds::cc_hash_max_collision_check_resize_trigger< External_Load_Access, Size_Type > – A resize trigger policy based on collision checks. It keeps the simulated load factor lower than some given load factor."
---

<p>__gnu_pbds::cc_hash_max_collision_check_resize_trigger&lt; External_Load_Access, Size_Type &gt; – A resize trigger policy based on collision checks. It keeps the simulated load factor lower than some given load factor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>enum { external_load_access }
typedef Size_Type size_type</code></pre><h3>Public Member Functions</h3><pre><code>cc_hash_max_collision_check_resize_trigger (float load=0.5)
Default constructor, or constructor taking load, a __load factor which it will attempt to maintain. float get_load () const
Returns the current load. void set_load (float load)
Sets the load; does not resize the container. void swap (cc_hash_max_collision_check_resize_trigger&lt; External_Load_Access, Size_Type &gt; &amp;other)</code></pre><h3>Protected Member Functions</h3><p>bool is_grow_needed (size_type size, size_type num_entries) const Queries whether a grow is needed. This method is called only if this object indicated is needed. bool is_resize_needed () const Queries whether a resize is needed. void notify_cleared () Notifies the table was cleared. void notify_erase_search_collision () Notifies a search encountered a collision. void notify_erase_search_end () Notifies a search ended. void notify_erase_search_start () Notifies an erase search started. void notify_erased (size_type num_entries) Notifies an element was erased. void notify_externally_resized (size_type new_size) Notifies the table was resized externally. void notify_find_search_collision () Notifies a search encountered a collision. void notify_find_search_end () Notifies a search ended. void notify_find_search_start () Notifies a find search started. void notify_insert_search_collision () Notifies a search encountered a collision. void notify_insert_search_end () Notifies a search ended. void notify_insert_search_start () Notifies an insert search started. void notify_inserted (size_type num_entries) Notifies an element was inserted. void notify_resized (size_type new_size) Notifies the table was resized as a result of this object's signifying that a resize is needed.</p><h2>Detailed Description</h2> <h3>template&lt;bool External_Load_Access = false, typename Size_Type = std::size_t&gt;</h3>
<p>class __gnu_pbds::cc_hash_max_collision_check_resize_trigger&lt; External_Load_Access, Size_Type &gt;&quot;A resize trigger policy based on collision checks. It keeps the simulated load factor lower than some given load factor.</p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;bool External_Load_Access = false, typename Size_Type = std::size_t&gt; anonymous enum</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>external_load_access </i></b></dt> 
<dd>Specifies whether the load factor can be accessed externally. The two options have different trade-offs in terms of flexibility, genericity, and encapsulation.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::cc_hash_max_collision_check_resize_trigger (float load = 0.5)</h3>
<p>Default constructor, or constructor taking load, a __load factor which it will attempt to maintain.</p> <h2>Member Function Documentation</h2> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; float <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::get_load () const [inline]</h3>
<p>Returns the current load.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; bool <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::is_grow_needed (size_type size, size_type num_entries) const [inline], [protected]</h3>
<p>Queries whether a grow is needed. This method is called only if this object indicated is needed.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; bool <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::is_resize_needed () const [inline], [protected]</h3>
<p>Queries whether a resize is needed.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_cleared () [protected]</h3>
<p>Notifies the table was cleared.</p>
<p>References <b>notify_resized()</b>.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_erase_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_erase_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_erase_search_start () [inline], [protected]</h3>
<p>Notifies an erase search started.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_erased (size_type num_entries) [inline], [protected]</h3>
<p>Notifies an element was erased.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_externally_resized (size_type new_size) [protected]</h3>
<p>Notifies the table was resized externally.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_find_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_find_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_find_search_start () [inline], [protected]</h3>
<p>Notifies a find search started.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_insert_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_insert_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_insert_search_start () [inline], [protected]</h3>
<p>Notifies an insert search started.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_inserted (size_type num_entries) [inline], [protected]</h3>
<p>Notifies an element was inserted.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::notify_resized (size_type new_size) [protected]</h3>
<p>Notifies the table was resized as a result of this object's signifying that a resize is needed.</p>
<p>Referenced by <b>notify_cleared()</b>.</p> <h3>template&lt;bool External_Load_Access, typename Size_Type&gt; void <b>__gnu_pbds::cc_hash_max_collision_check_resize_trigger</b>&lt; External_Load_Access, Size_Type &gt;::set_load (float load)</h3>
<p>Sets the load; does not resize the container.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
