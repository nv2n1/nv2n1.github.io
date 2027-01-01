---
title: "__gnu_pbds::detail::resize_policy(3)"
name: "__gnu_pbds-detail-resize_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-resize_policy/"
description: "__gnu_pbds::detail::resize_policy< _Tp > – Resize policy for binary heap."
---

<p>__gnu_pbds::detail::resize_policy&lt; _Tp &gt; – Resize policy for binary heap.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;resize_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Tp size_type</code></pre><h3>Public Member Functions</h3><pre><code>resize_policy (const resize_policy &amp;other)
size_type get_new_size_for_arbitrary (size_type) const
size_type get_new_size_for_grow () const
size_type get_new_size_for_shrink () const
bool grow_needed (size_type) const
void notify_arbitrary (size_type)
void notify_grow_resize ()
void notify_shrink_resize ()
bool resize_needed_for_grow (size_type) const
bool resize_needed_for_shrink (size_type) const
bool shrink_needed (size_type) const
void swap (resize_policy&lt; _Tp &gt; &amp;)</code></pre><h3>Static Public Attributes</h3><p>static const _Tp min_size</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_pbds::detail::resize_policy&lt; _Tp &gt;&quot;Resize policy for binary heap.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
