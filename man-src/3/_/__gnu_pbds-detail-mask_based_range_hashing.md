---
title: "__gnu_pbds::detail::mask_based_range_hashing(3)"
name: "__gnu_pbds-detail-mask_based_range_hashing"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-mask_based_range_hashing/"
description: "__gnu_pbds::detail::mask_based_range_hashing< Size_Type > – Range hashing policy."
---

<p>__gnu_pbds::detail::mask_based_range_hashing&lt; Size_Type &gt; – Range hashing policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mask_based_range_hashing.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::direct_mask_range_hashing&lt; size_type &gt;.</p><h3>Protected Types</h3><pre><code>typedef Size_Type size_type</code></pre><h3>Protected Member Functions</h3><pre><code>void notify_resized (size_type size)
size_type range_hash (size_type hash) const
void swap (mask_based_range_hashing &amp;other)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Size_Type&gt;</h3>
<p>class __gnu_pbds::detail::mask_based_range_hashing&lt; Size_Type &gt;&quot;Range hashing policy.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
