---
title: "std::chrono::::steady_clock(3)"
name: "std-chrono-steady_clock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-chrono-steady_clock/"
description: "std::chrono::steady_clock – Monotonic clock."
---

<p>std::chrono::steady_clock – Monotonic clock.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;chrono&gt;</code></pre><h3>Public Types</h3><pre><code>typedef chrono::nanoseconds duration
typedef duration::period period
typedef duration::rep rep
typedef chrono::time_point&lt; steady_clock, duration &gt; time_point</code></pre><h3>Static Public Member Functions</h3><p>static time_point now () noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool is_steady</p><h2>Detailed Description</h2>
<p>Monotonic clock.</p>
<p>Time returned has the property of only increasing at a uniform rate.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
