---
title: "__gnu_pbds::quadratic_probe_fn(3)"
name: "__gnu_pbds-quadratic_probe_fn"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-quadratic_probe_fn/"
description: "__gnu_pbds::quadratic_probe_fn< Size_Type > – A probe sequence policy using square increments."
---

<p>__gnu_pbds::quadratic_probe_fn&lt; Size_Type &gt; – A probe sequence policy using square increments.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef Size_Type size_type</code></pre><h3>Public Member Functions</h3><pre><code>void swap (quadratic_probe_fn&lt; Size_Type &gt; &amp;other)</code></pre><h3>Protected Member Functions</h3><p>size_type operator() (size_type i) const Returns the i-th offset from the hash value.</p><h2>Detailed Description</h2> <h3>template&lt;typename Size_Type = std::size_t&gt;</h3>
<p>class __gnu_pbds::quadratic_probe_fn&lt; Size_Type &gt;&quot;A probe sequence policy using square increments.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Size_Type&gt; <b>quadratic_probe_fn</b>&lt; Size_Type &gt;::size_type <b>__gnu_pbds::quadratic_probe_fn</b>&lt; Size_Type &gt;::operator() (size_type i) const [inline], [protected]</h3>
<p>Returns the i-th offset from the hash value.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
