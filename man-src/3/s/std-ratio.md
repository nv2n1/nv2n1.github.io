---
title: "std::ratio(3)"
name: "std-ratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-ratio/"
description: "std::ratio< _Num, _Den > – Provides compile-time rational arithmetic."
---

<p>std::ratio&lt; _Num, _Den &gt; – Provides compile-time rational arithmetic.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ratio&gt;</code></pre><h3>Public Types</h3><pre><code>typedef ratio&lt; num, den &gt; type</code></pre><h3>Static Public Attributes</h3><p>static constexpr intmax_t den static constexpr intmax_t num</p><h2>Detailed Description</h2> <h3>template&lt;intmax_t _Num, intmax_t _Den = 1&gt;</h3>
<p>struct std::ratio&lt; _Num, _Den &gt;&quot;Provides compile-time rational arithmetic.</p>
<p>This class template represents any finite rational number with a numerator and denominator representable by compile-time constants of type intmax_t. The ratio is simplified when instantiated.</p>

<p>For example:</p>

<pre>std::ratio&lt;7,-21&gt;::num == -1;
std::ratio&lt;7,-21&gt;::den == 3;
</pre>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
