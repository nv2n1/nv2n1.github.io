---
title: "__gnu_pbds::sample_resize_trigger(3)"
name: "__gnu_pbds-sample_resize_trigger"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_resize_trigger/"
description: "__gnu_pbds::sample_resize_trigger – A sample resize trigger policy."
---

<p>__gnu_pbds::sample_resize_trigger – A sample resize trigger policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_resize_trigger.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type
Size type.</code></pre><h3>Public Member Functions</h3><p>sample_resize_trigger () Default constructor. sample_range_hashing (const sample_resize_trigger &amp;) Copy constructor. void swap (sample_resize_trigger &amp;) Swaps content.</p><h3>Protected Member Functions</h3><p>bool is_grow_needed (size_type size, size_type num_entries) const Queries whether a grow is needed. bool is_resize_needed () const Queries whether a resize is needed. void notify_cleared () Notifies the table was cleared. void notify_erase_search_collision () Notifies a search encountered a collision. void notify_erase_search_end () Notifies a search ended. void notify_erase_search_start () Notifies a search started. void notify_erased (size_type num_entries) Notifies an element was erased. void notify_externally_resized (size_type new_size) Notifies the table was resized externally. void notify_find_search_collision () Notifies a search encountered a collision. void notify_find_search_end () Notifies a search ended. void notify_find_search_start () Notifies a search started. void notify_insert_search_collision () Notifies a search encountered a collision. void notify_insert_search_end () Notifies a search ended. void notify_insert_search_start () Notifies a search started. void notify_inserted (size_type num_entries) Notifies an element was inserted. the total number of entries in the table is num_entries. void notify_resized (size_type new_size) Notifies the table was resized as a result of this object's signifying that a resize is needed.</p><h2>Detailed Description</h2>
<p>A sample resize trigger policy.</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::size_t <b>__gnu_pbds::sample_resize_trigger::size_type</b></h3>
<p>Size type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_resize_trigger::sample_resize_trigger ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_range_hashing()</b>, and <b>swap()</b>.</p> <h2>Member Function Documentation</h2> <h3>bool __gnu_pbds::sample_resize_trigger::is_grow_needed (<b>size_type</b> size, <b>size_type</b> num_entries) const [inline], [protected]</h3>
<p>Queries whether a grow is needed.</p> <h3>bool __gnu_pbds::sample_resize_trigger::is_resize_needed () const [inline], [protected]</h3>
<p>Queries whether a resize is needed.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_cleared () [protected]</h3>
<p>Notifies the table was cleared.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_erase_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_erase_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_erase_search_start () [inline], [protected]</h3>
<p>Notifies a search started.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_erased (<b>size_type</b> num_entries) [inline], [protected]</h3>
<p>Notifies an element was erased.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_externally_resized (<b>size_type</b> new_size) [protected]</h3>
<p>Notifies the table was resized externally.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_find_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_find_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_find_search_start () [inline], [protected]</h3>
<p>Notifies a search started.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_insert_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_insert_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_insert_search_start () [inline], [protected]</h3>
<p>Notifies a search started.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_inserted (<b>size_type</b> num_entries) [inline], [protected]</h3>
<p>Notifies an element was inserted. the total number of entries in the table is num_entries.</p> <h3>void __gnu_pbds::sample_resize_trigger::notify_resized (<b>size_type</b> new_size) [protected]</h3>
<p>Notifies the table was resized as a result of this object's signifying that a resize is needed.</p> <h3>__gnu_pbds::sample_resize_trigger::sample_range_hashing (const <b>sample_resize_trigger</b> &amp; )</h3>
<p>Copy constructor.</p>
<p>References <b>sample_resize_trigger()</b>.</p> <h3>void __gnu_pbds::sample_resize_trigger::swap (<b>sample_resize_trigger</b> &amp; ) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_resize_trigger()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
