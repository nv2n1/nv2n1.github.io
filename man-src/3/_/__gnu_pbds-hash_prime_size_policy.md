---
title: "__gnu_pbds::hash_prime_size_policy(3)"
name: "__gnu_pbds-hash_prime_size_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-hash_prime_size_policy/"
description: "__gnu_pbds::hash_prime_size_policy – A size policy whose sequence of sizes form a nearly-exponential sequence of primes."
---

<p>__gnu_pbds::hash_prime_size_policy – A size policy whose sequence of sizes form a nearly-exponential sequence of primes.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::size_t size_type
Size type.</code></pre><h3>Public Member Functions</h3><pre><code>hash_prime_size_policy (size_type start_size=8)
Default constructor, or onstructor taking a start_size The policy will use the sequence of sizes approximately start_size, start_size* 2, start_size* 2^2, ... void swap (hash_prime_size_policy &amp;other)</code></pre><h3>Protected Member Functions</h3><p>size_type get_nearest_larger_size (size_type size) const size_type get_nearest_smaller_size (size_type size) const</p><h2>Detailed Description</h2>
<p>A size policy whose sequence of sizes form a nearly-exponential sequence of primes.</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::size_t <b>__gnu_pbds::hash_prime_size_policy::size_type</b></h3>
<p>Size type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::hash_prime_size_policy::hash_prime_size_policy (<b>size_type</b> start_size = 8) [inline]</h3>
<p>Default constructor, or onstructor taking a start_size The policy will use the sequence of sizes approximately start_size, start_size* 2, start_size* 2^2, ...</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
