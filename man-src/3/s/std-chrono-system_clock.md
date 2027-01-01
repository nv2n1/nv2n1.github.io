---
title: "std::chrono::::system_clock(3)"
name: "std-chrono-system_clock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-chrono-system_clock/"
description: "std::chrono::system_clock – System clock."
---

<p>std::chrono::system_clock – System clock.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;chrono&gt;</code></pre><h3>Public Types</h3><pre><code>typedef chrono::nanoseconds duration
typedef duration::period period
typedef duration::rep rep
typedef chrono::time_point&lt; system_clock, duration &gt; time_point</code></pre><h3>Static Public Member Functions</h3><p>static _GLIBCXX_TIME_BITS64_ABI_TAG time_point from_time_t (std::time_t __t) noexcept static time_point now () noexcept static _GLIBCXX_TIME_BITS64_ABI_TAG std::time_t to_time_t (const time_point &amp;__t) noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool is_steady</p><h2>Detailed Description</h2>
<p>System clock.</p>
<p>Time returned represents wall time from the system-wide clock.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
