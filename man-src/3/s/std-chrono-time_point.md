---
title: "std::chrono::time_point(3)"
name: "std-chrono-time_point"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-chrono-time_point/"
description: "std::chrono::time_point< _Clock, _Dur > – chrono::time_point represents a point in time as measured by a clock"
---

<p>std::chrono::time_point&lt; _Clock, _Dur &gt; – chrono::time_point represents a point in time as measured by a clock</p>
 <h2>SYNOPSIS</h2>
<h3>Public Types</h3><pre><code>typedef _Clock clock
typedef _Dur duration
typedef duration::period period
typedef duration::rep rep</code></pre><h3>Public Member Functions</h3><p>constexpr time_point (const duration &amp;__dur) template&lt;typename _Dur2, typename = _Require&lt;is_convertible&lt;_Dur2, _Dur&gt;&gt;&gt; constexpr time_point (const time_point&lt; clock, _Dur2 &gt; &amp;__t) constexpr time_point &amp; operator+= (const duration &amp;__dur) constexpr time_point &amp; operator-= (const duration &amp;__dur) constexpr duration time_since_epoch () const</p><h3>Static Public Member Functions</h3><p>static constexpr time_point max () noexcept static constexpr time_point min () noexcept</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)</code></pre><p>template&lt;typename _Clock, typename _Dur1, typename _Rep2, typename _Period2&gt; constexpr time_point&lt; _Clock, typename common_type&lt; _Dur1, duration&lt; _Rep2, _Period2 &gt; &gt;::type &gt; operator+ (const time_point&lt; _Clock, _Dur1 &gt; &amp;__lhs, const duration&lt; _Rep2, _Period2 &gt; &amp;__rhs) Adjust a time point forwards by the given duration.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Clock, typename _Dur&gt;</h3>
<p>struct std::chrono::time_point&lt; _Clock, _Dur &gt;&quot;chrono::time_point represents a point in time as measured by a clock</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
