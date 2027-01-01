---
title: "__gnu_pbds::sample_size_policy(3)"
name: "__gnu_pbds-sample_size_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_size_policy/"
description: "__gnu_pbds::sample_size_policy – A sample size policy."
---

<p>__gnu_pbds::sample_size_policy – A sample size policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_size_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type
Size type.</code></pre><h3>Public Member Functions</h3><p>sample_size_policy () Default constructor. sample_range_hashing (const sample_size_policy &amp;) Copy constructor. void swap (sample_size_policy &amp;other) Swaps content.</p><h3>Protected Member Functions</h3><p>size_type get_nearest_larger_size (size_type size) const Given a __size size, returns a __size that is larger. size_type get_nearest_smaller_size (size_type size) const Given a __size size, returns a __size that is smaller.</p><h2>Detailed Description</h2>
<p>A sample size policy.</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::size_t <b>__gnu_pbds::sample_size_policy::size_type</b></h3>
<p>Size type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_size_policy::sample_size_policy ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_range_hashing()</b>, and <b>swap()</b>.</p> <h2>Member Function Documentation</h2> <h3><b>size_type</b> __gnu_pbds::sample_size_policy::get_nearest_larger_size (<b>size_type</b> size) const [inline], [protected]</h3>
<p>Given a __size size, returns a __size that is larger.</p> <h3><b>size_type</b> __gnu_pbds::sample_size_policy::get_nearest_smaller_size (<b>size_type</b> size) const [inline], [protected]</h3>
<p>Given a __size size, returns a __size that is smaller.</p> <h3>__gnu_pbds::sample_size_policy::sample_range_hashing (const <b>sample_size_policy</b> &amp; )</h3>
<p>Copy constructor.</p>
<p>References <b>sample_size_policy()</b>.</p> <h3>void __gnu_pbds::sample_size_policy::swap (<b>sample_size_policy</b> &amp; other) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_size_policy()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
