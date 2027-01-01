---
title: "__gnu_pbds::sample_ranged_probe_fn(3)"
name: "__gnu_pbds-sample_ranged_probe_fn"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_ranged_probe_fn/"
description: "__gnu_pbds::sample_ranged_probe_fn – A sample ranged-probe functor."
---

<p>__gnu_pbds::sample_ranged_probe_fn – A sample ranged-probe functor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_ranged_probe_fn.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type</code></pre><h3>Public Member Functions</h3><pre><code>sample_ranged_probe_fn (const sample_ranged_probe_fn &amp;)
void swap (sample_ranged_probe_fn &amp;)</code></pre><h3>Protected Member Functions</h3><p>void notify_resized (size_type) size_type operator() (key_const_reference, std::size_t, size_type) const</p><h2>Detailed Description</h2>
<p>A sample ranged-probe functor.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
