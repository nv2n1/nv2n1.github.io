---
title: "__gnu_pbds::sample_resize_policy(3)"
name: "__gnu_pbds-sample_resize_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_resize_policy/"
description: "__gnu_pbds::sample_resize_policy – A sample resize policy."
---

<p>__gnu_pbds::sample_resize_policy – A sample resize policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_resize_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type
Size type.</code></pre><h3>Public Member Functions</h3><p>sample_resize_policy () Default constructor. sample_range_hashing (const sample_resize_policy &amp;other) Copy constructor. void swap (sample_resize_policy &amp;other) Swaps content.</p><h3>Protected Member Functions</h3><p>size_type get_new_size (size_type size, size_type num_used_e) const Queries what the new size should be. bool is_resize_needed () const Queries whether a resize is needed. void notify_cleared () Notifies the table was cleared. void notify_erase_search_collision () Notifies a search encountered a collision. void notify_erase_search_end () Notifies a search ended. void notify_erase_search_start () Notifies a search started. void notify_erased (size_type num_e) Notifies an element was erased. void notify_find_search_collision () Notifies a search encountered a collision. void notify_find_search_end () Notifies a search ended. void notify_find_search_start () Notifies a search started. void notify_insert_search_collision () Notifies a search encountered a collision. void notify_insert_search_end () Notifies a search ended. void notify_insert_search_start () Notifies a search started. void notify_inserted (size_type num_e) Notifies an element was inserted. void notify_resized (size_type new_size) Notifies the table was resized to new_size.</p><h2>Detailed Description</h2>
<p>A sample resize policy.</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::size_t <b>__gnu_pbds::sample_resize_policy::size_type</b></h3>
<p>Size type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_resize_policy::sample_resize_policy ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_range_hashing()</b>, and <b>swap()</b>.</p> <h2>Member Function Documentation</h2> <h3><b>size_type</b> __gnu_pbds::sample_resize_policy::get_new_size (<b>size_type</b> size, <b>size_type</b> num_used_e) const [protected]</h3>
<p>Queries what the new size should be.</p> <h3>bool __gnu_pbds::sample_resize_policy::is_resize_needed () const [inline], [protected]</h3>
<p>Queries whether a resize is needed.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_cleared () [protected]</h3>
<p>Notifies the table was cleared.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_erase_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_erase_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_erase_search_start () [inline], [protected]</h3>
<p>Notifies a search started.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_erased (<b>size_type</b> num_e) [inline], [protected]</h3>
<p>Notifies an element was erased.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_find_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_find_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_find_search_start () [inline], [protected]</h3>
<p>Notifies a search started.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_insert_search_collision () [inline], [protected]</h3>
<p>Notifies a search encountered a collision.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_insert_search_end () [inline], [protected]</h3>
<p>Notifies a search ended.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_insert_search_start () [inline], [protected]</h3>
<p>Notifies a search started.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_inserted (<b>size_type</b> num_e) [inline], [protected]</h3>
<p>Notifies an element was inserted.</p> <h3>void __gnu_pbds::sample_resize_policy::notify_resized (<b>size_type</b> new_size) [protected]</h3>
<p>Notifies the table was resized to new_size.</p> <h3>__gnu_pbds::sample_resize_policy::sample_range_hashing (const <b>sample_resize_policy</b> &amp; other)</h3>
<p>Copy constructor.</p>
<p>References <b>sample_resize_policy()</b>.</p> <h3>void __gnu_pbds::sample_resize_policy::swap (<b>sample_resize_policy</b> &amp; other) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_resize_policy()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
