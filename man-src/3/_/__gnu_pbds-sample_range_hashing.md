---
title: "__gnu_pbds::sample_range_hashing(3)"
name: "__gnu_pbds-sample_range_hashing"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_range_hashing/"
description: "__gnu_pbds::sample_range_hashing – A sample range-hashing functor."
---

<p>__gnu_pbds::sample_range_hashing – A sample range-hashing functor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_range_hashing.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type
Size type.</code></pre><h3>Public Member Functions</h3><p>sample_range_hashing () Default constructor. sample_range_hashing (const sample_range_hashing &amp;other) Copy constructor. void swap (sample_range_hashing &amp;other) Swaps content.</p><h3>Protected Member Functions</h3><p>void notify_resized (size_type) Notifies the policy object that the container's size has changed to argument's size. size_type operator() (size_type) const Transforms the __hash value hash into a ranged-hash value.</p><h2>Detailed Description</h2>
<p>A sample range-hashing functor.</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::size_t <b>__gnu_pbds::sample_range_hashing::size_type</b></h3>
<p>Size type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_range_hashing::sample_range_hashing ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_range_hashing()</b>, and <b>swap()</b>.</p> <h3>__gnu_pbds::sample_range_hashing::sample_range_hashing (const sample_range_hashing &amp; other)</h3>
<p>Copy constructor.</p>
<p>References <b>sample_range_hashing()</b>.</p> <h2>Member Function Documentation</h2> <h3>void __gnu_pbds::sample_range_hashing::notify_resized (<b>size_type</b> ) [protected]</h3>
<p>Notifies the policy object that the container's size has changed to argument's size.</p> <h3><b>size_type</b> __gnu_pbds::sample_range_hashing::operator() (<b>size_type</b> ) const [inline], [protected]</h3>
<p>Transforms the __hash value hash into a ranged-hash value.</p> <h3>void __gnu_pbds::sample_range_hashing::swap (<b>sample_range_hashing</b> &amp; other) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_range_hashing()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
