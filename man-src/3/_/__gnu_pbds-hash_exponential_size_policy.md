---
title: "__gnu_pbds::hash_exponential_size_policy(3)"
name: "__gnu_pbds-hash_exponential_size_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-hash_exponential_size_policy/"
description: "__gnu_pbds::hash_exponential_size_policy< Size_Type > – A size policy whose sequence of sizes form an exponential sequence (typically powers of 2."
---

<p>__gnu_pbds::hash_exponential_size_policy&lt; Size_Type &gt; – A size policy whose sequence of sizes form an exponential sequence (typically powers of 2.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::hash_standard_resize_policy&lt; Size_Policy, Trigger_Policy, External_Size_Access, Size_Type &gt;.</p><h3>Public Types</h3><pre><code>typedef Size_Type size_type</code></pre><h3>Public Member Functions</h3><pre><code>hash_exponential_size_policy (size_type start_size=8, size_type grow_factor=2)
Default constructor, or onstructor taking a start_size, or constructor taking a start size and grow_factor. The policy will use the sequence of sizes start_size, start_size* grow_factor, start_size* grow_factor^2, ... void swap (hash_exponential_size_policy&lt; Size_Type &gt; &amp;other)</code></pre><h3>Protected Member Functions</h3><p>size_type get_nearest_larger_size (size_type size) const size_type get_nearest_smaller_size (size_type size) const</p><h2>Detailed Description</h2> <h3>template&lt;typename Size_Type = std::size_t&gt;</h3>
<p>class __gnu_pbds::hash_exponential_size_policy&lt; Size_Type &gt;&quot;A size policy whose sequence of sizes form an exponential sequence (typically powers of 2.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Size_Type&gt; <b>__gnu_pbds::hash_exponential_size_policy</b>&lt; Size_Type &gt;::hash_exponential_size_policy (size_type start_size = 8, size_type grow_factor = 2)</h3>
<p>Default constructor, or onstructor taking a start_size, or constructor taking a start size and grow_factor. The policy will use the sequence of sizes start_size, start_size* grow_factor, start_size* grow_factor^2, ...</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
