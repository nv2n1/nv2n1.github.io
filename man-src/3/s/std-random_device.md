---
title: "std::random_device(3)"
name: "std-random_device"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-random_device/"
description: "std::random_device"
---

<p>std::random_device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef unsigned int result_type</code></pre><h3>Public Member Functions</h3><p>random_device (const random_device &amp;)=delete random_device (const std::string &amp;__token) double entropy () const noexcept result_type operator() () void operator= (const random_device &amp;)=delete</p><h3>Static Public Member Functions</h3><pre><code>static constexpr result_type max ()
static constexpr result_type min ()</code></pre><h2>Detailed Description</h2>
<p>A standard interface to a platform-specific non-deterministic random number generator (if any are available).</p> <h2>Member Typedef Documentation</h2> <h3>typedef unsigned int <b>std::random_device::result_type</b></h3>
<p>The type of the generated random value.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
