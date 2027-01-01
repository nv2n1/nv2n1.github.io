---
title: "std::literals_chrono::literals(3)"
name: "std-literals_chrono-literals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-literals_chrono-literals/"
description: "std::literals::chrono_literals"
---

<p>std::literals::chrono_literals</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>template&lt;char... _Digits&gt; constexpr chrono::hours operator''h () Literal suffix for durations of type std::chrono::hours. constexpr chrono::duration&lt; long double, ratio&lt; 3600, 1 &gt; &gt; operator''h (long double __hours) Literal suffix for durations representing non-integer hours. template&lt;char... _Digits&gt; constexpr chrono::minutes operator''min () Literal suffix for durations of type std::chrono::minutes. constexpr chrono::duration&lt; long double, ratio&lt; 60, 1 &gt; &gt; operator''min (long double __mins) Literal suffix for durations representing non-integer minutes. template&lt;char... _Digits&gt; constexpr chrono::milliseconds operator''ms () Literal suffix for durations of type std::chrono::milliseconds. constexpr chrono::duration&lt; long double, milli &gt; operator''ms (long double __msecs) Literal suffix for durations representing non-integer milliseconds. template&lt;char... _Digits&gt; constexpr chrono::nanoseconds operator''ns () Literal suffix for durations of type std::chrono::nanoseconds. constexpr chrono::duration&lt; long double, nano &gt; operator''ns (long double __nsecs) Literal suffix for durations representing non-integer nanoseconds. template&lt;char... _Digits&gt; constexpr chrono::seconds operator''s () Literal suffix for durations of type std::chrono::seconds. constexpr chrono::duration&lt; long double &gt; operator''s (long double __secs) Literal suffix for durations representing non-integer seconds. template&lt;char... _Digits&gt; constexpr chrono::microseconds operator''us () Literal suffix for durations of type std::chrono::microseconds. constexpr chrono::duration&lt; long double, micro &gt; operator''us (long double __usecs) Literal suffix for durations representing non-integer microseconds.</p><h2>Detailed Description</h2>
<p>ISO C++ 2014 namespace for suffixes for duration literals.</p>

<p>These suffixes can be used to create chrono::duration values with tick periods of hours, minutes, seconds, milliseconds, microseconds or nanoseconds. For example, std::chrono::seconds(5) can be written as 5s after making the suffix visible in the current scope. The suffixes can be made visible by a using-directive or using-declaration such as:</p>
<ul> <li>using namespace std::chrono_literals;</li> <li>using namespace std::literals;</li> <li>using namespace std::chrono;</li> <li>using namespace std;</li> <li>using std::chrono_literals::operator&quot;&quot;s;</li>
</ul>
<p>The result of these suffixes on an integer literal is one of the standard typedefs such as std::chrono::hours. The result on a floating-point literal is a duration type with the specified tick period and an unspecified floating-point representation, for example 1.5e2ms might be equivalent to chrono::duration&lt;long double, chrono::milli&gt;(1.5e2).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
