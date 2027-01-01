---
title: "__gnu_pbds::direct_mod_range_hashing(3)"
name: "__gnu_pbds-direct_mod_range_hashing"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-direct_mod_range_hashing/"
description: "__gnu_pbds::direct_mod_range_hashing< Size_Type > – A mod range-hashing class (uses the modulo function)."
---

<p>__gnu_pbds::direct_mod_range_hashing&lt; Size_Type &gt; – A mod range-hashing class (uses the modulo function).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::mod_based_range_hashing&lt; std::size_t &gt;.</p><h3>Public Types</h3><pre><code>typedef Size_Type size_type</code></pre><h3>Public Member Functions</h3><pre><code>void swap (direct_mod_range_hashing&lt; Size_Type &gt; &amp;other)</code></pre><h3>Protected Member Functions</h3><pre><code>void notify_resized (size_type s)
void notify_resized (size_type size)
size_type operator() (size_type hash) const
Transforms the __hash value hash into a ranged-hash value (using a modulo operation). size_type range_hash (size_type s) const
void swap (mod_based_range_hashing &amp;other)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Size_Type = std::size_t&gt;</h3>
<p>class __gnu_pbds::direct_mod_range_hashing&lt; Size_Type &gt;&quot;A mod range-hashing class (uses the modulo function).</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Size_Type&gt; <b>direct_mod_range_hashing</b>&lt; Size_Type &gt;::size_type <b>__gnu_pbds::direct_mod_range_hashing</b>&lt; Size_Type &gt;::operator() (size_type hash) const [inline], [protected]</h3>
<p>Transforms the __hash value hash into a ranged-hash value (using a modulo operation).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
