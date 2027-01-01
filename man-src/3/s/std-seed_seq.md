---
title: "std::seed_seq(3)"
name: "std-seed_seq"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-seed_seq/"
description: "std::seed_seq – The seed_seq class generates sequences of seeds for random number generators."
---

<p>std::seed_seq – The seed_seq class generates sequences of seeds for random number generators.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef uint_least32_t result_type</code></pre><h3>Public Member Functions</h3><p>seed_seq () noexcept template&lt;typename _InputIterator&gt; seed_seq (_InputIterator __begin, _InputIterator __end) seed_seq (const seed_seq &amp;)=delete template&lt;typename _IntType, typename = _Require&lt;is_integral&lt;_IntType&gt;&gt;&gt; seed_seq (std::initializer_list&lt; _IntType &gt; __il) template&lt;typename _RandomAccessIterator&gt; void generate (_RandomAccessIterator __begin, _RandomAccessIterator __end) seed_seq &amp; operator= (const seed_seq &amp;)=delete template&lt;typename _OutputIterator&gt; void param (_OutputIterator __dest) const size_t size () const noexcept</p><h2>Detailed Description</h2>
<p>The seed_seq class generates sequences of seeds for random number generators.</p> <h2>Member Typedef Documentation</h2> <h3>typedef uint_least32_t <b>std::seed_seq::result_type</b></h3>
<p>The type of the seed vales.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::seed_seq::seed_seq () [inline], [noexcept]</h3>
<p>Default constructor.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
