---
title: "__gnu_pbds::sample_probe_fn(3)"
name: "__gnu_pbds-sample_probe_fn"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_probe_fn/"
description: "__gnu_pbds::sample_probe_fn – A sample probe policy."
---

<p>__gnu_pbds::sample_probe_fn – A sample probe policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_probe_fn.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type</code></pre><h3>Public Member Functions</h3><p>sample_probe_fn () Default constructor. sample_probe_fn (const sample_probe_fn &amp;) Copy constructor. void swap (sample_probe_fn &amp;) Swaps content.</p><h3>Protected Member Functions</h3><p>size_type operator() (key_const_reference r_key, size_type i) const Returns the i-th offset from the hash value of some key r_key.</p><h2>Detailed Description</h2>
<p>A sample probe policy.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_probe_fn::sample_probe_fn ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_probe_fn()</b>, and <b>swap()</b>.</p> <h3>__gnu_pbds::sample_probe_fn::sample_probe_fn (const sample_probe_fn &amp; )</h3>
<p>Copy constructor.</p>
<p>References <b>sample_probe_fn()</b>.</p> <h2>Member Function Documentation</h2> <h3>size_type __gnu_pbds::sample_probe_fn::operator() (key_const_reference r_key, size_type i) const [inline], [protected]</h3>
<p>Returns the i-th offset from the hash value of some key r_key.</p> <h3>void __gnu_pbds::sample_probe_fn::swap (<b>sample_probe_fn</b> &amp; ) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_probe_fn()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
