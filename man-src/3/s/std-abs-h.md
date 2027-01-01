---
title: "std::abs.h(3)"
name: "std-abs-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-abs-h/"
description: "std_abs.h"
---

<p>std_abs.h</p> <h2>SYNOPSIS</h2>
<h3>Namespaces</h3><p>namespace std ISO C++ entities toplevel namespace is std.</p><h3>Functions</h3><pre><code>constexpr double std::abs (double __x)
constexpr float std::abs (float __x)
long std::abs (long __i)
constexpr long double std::abs (long double __x)
long long std::abs (long long __x)
template&lt;typename _Tp, typename _Abi, typename..., typename _R = _Math_return_type_t&lt; decltype(std::abs(declval&lt;double&gt;())), _Tp, _Abi&gt;&gt; enable_if_t&lt; is_floating_point_v&lt; _Tp &gt;, _R &gt; std::abs (simd&lt; _Tp, _Abi &gt; __x)</code></pre><h2>Detailed Description</h2>
<p>This is an internal header file, included by other library headers. Do not attempt to use it directly. Instead, include &lt;cmath&gt; or &lt; cstdlib&gt;.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
