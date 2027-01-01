---
title: "__gnu_pbds::sample_ranged_hash_fn(3)"
name: "__gnu_pbds-sample_ranged_hash_fn"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_ranged_hash_fn/"
description: "__gnu_pbds::sample_ranged_hash_fn – A sample ranged-hash functor."
---

<p>__gnu_pbds::sample_ranged_hash_fn – A sample ranged-hash functor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_ranged_hash_fn.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type</code></pre><h3>Public Member Functions</h3><p>sample_ranged_hash_fn () Default constructor. sample_ranged_hash_fn (const sample_ranged_hash_fn &amp;) Copy constructor. void swap (sample_ranged_hash_fn &amp;) Swaps content.</p><h3>Protected Member Functions</h3><p>void notify_resized (size_type) Notifies the policy object that the container's __size has changed to size. size_type operator() (key_const_reference) const Transforms key_const_reference into a position within the table.</p><h2>Detailed Description</h2>
<p>A sample ranged-hash functor.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_ranged_hash_fn::sample_ranged_hash_fn ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_ranged_hash_fn()</b>, and <b>swap()</b>.</p> <h3>__gnu_pbds::sample_ranged_hash_fn::sample_ranged_hash_fn (const sample_ranged_hash_fn &amp; )</h3>
<p>Copy constructor.</p>
<p>References <b>sample_ranged_hash_fn()</b>.</p> <h2>Member Function Documentation</h2> <h3>void __gnu_pbds::sample_ranged_hash_fn::notify_resized (size_type ) [protected]</h3>
<p>Notifies the policy object that the container's __size has changed to size.</p> <h3>size_type __gnu_pbds::sample_ranged_hash_fn::operator() (key_const_reference ) const [inline], [protected]</h3>
<p>Transforms key_const_reference into a position within the table.</p> <h3>void __gnu_pbds::sample_ranged_hash_fn::swap (<b>sample_ranged_hash_fn</b> &amp; ) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_ranged_hash_fn()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
