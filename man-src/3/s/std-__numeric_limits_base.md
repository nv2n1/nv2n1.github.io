---
title: "std::__numeric_limits_base(3)"
name: "std-__numeric_limits_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__numeric_limits_base/"
description: "std::__numeric_limits_base – Part of std::numeric_limits."
---

<p>std::__numeric_limits_base – Part of std::numeric_limits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;limits&gt;</code></pre><p>Inherited by std::numeric_limits&lt; bool &gt;, std::numeric_limits&lt; char &gt;, std::numeric_limits&lt; char16_t &gt;, std::numeric_limits&lt; char32_t &gt;, std::numeric_limits&lt; const _Tp &gt;, std::numeric_limits&lt; const volatile _Tp &gt;, std::numeric_limits&lt; double &gt;, std::numeric_limits&lt; float &gt;, std::numeric_limits&lt; int &gt;, std::numeric_limits&lt; long &gt;, std::numeric_limits&lt; long double &gt;, std::numeric_limits&lt; long long &gt;, std::numeric_limits&lt; short &gt;, std::numeric_limits&lt; signed char &gt;, std::numeric_limits&lt; unsigned char &gt;, std::numeric_limits&lt; unsigned int &gt;, std::numeric_limits&lt; unsigned long &gt;, std::numeric_limits&lt; unsigned long long &gt;, std::numeric_limits&lt; unsigned short &gt;, std::numeric_limits&lt; volatile _Tp &gt;, std::numeric_limits&lt; wchar_t &gt;, and std::numeric_limits&lt; _Tp &gt;.</p><h3>Static Public Attributes</h3><p>static constexpr int digits static constexpr int digits10 static constexpr float_denorm_style has_denorm static constexpr bool has_denorm_loss static constexpr bool has_infinity static constexpr bool has_quiet_NaN static constexpr bool has_signaling_NaN static constexpr bool is_bounded static constexpr bool is_exact static constexpr bool is_iec559 static constexpr bool is_integer static constexpr bool is_modulo static constexpr bool is_signed static constexpr bool is_specialized static constexpr int max_digits10 static constexpr int max_exponent static constexpr int max_exponent10 static constexpr int min_exponent static constexpr int min_exponent10 static constexpr int radix static constexpr float_round_style round_style static constexpr bool tinyness_before static constexpr bool traps</p><h2>Detailed Description</h2>
<p>Part of std::numeric_limits.</p>
<p>The static const members are usable as integral constant expressions.</p>

<p><b>Note</b></p>
<p>This is a separate class for purposes of efficiency; you should only access these members as part of an instantiation of the std::numeric_limits class.</p> <h2>Member Data Documentation</h2> <h3>int std::__numeric_limits_base::digits [static], [constexpr]</h3>
<p>The number of radix digits that be represented without change: for integer types, the number of non-sign bits in the mantissa; for floating types, the number of radix digits in the mantissa.</p>
<p>Referenced by <b>std::generate_canonical()</b>, <b>std::independent_bits_engine&lt; _RandomNumberEngine, __w, _UIntType &gt;::operator()()</b>, and <b>std::linear_congruential_engine&lt; uint_fast32_t, 16807UL, 0UL, 2147483647UL &gt;::seed()</b>.</p> <h3>int std::__numeric_limits_base::digits10 [static], [constexpr]</h3>
<p>The number of base 10 digits that can be represented without change.</p> <h3><b>float_denorm_style</b> std::__numeric_limits_base::has_denorm [static], [constexpr]</h3>
<p>See std::float_denorm_style for more information.</p> <h3>bool std::__numeric_limits_base::has_denorm_loss [static], [constexpr]</h3>
<p>True if loss of accuracy is detected as a denormalization loss, rather than as an inexact result.</p> <h3>bool std::__numeric_limits_base::has_infinity [static], [constexpr]</h3>
<p>True if the type has a representation for positive infinity.</p> <h3>bool std::__numeric_limits_base::has_quiet_NaN [static], [constexpr]</h3>
<p>True if the type has a representation for a quiet (non-signaling) Not a Number.</p> <h3>bool std::__numeric_limits_base::has_signaling_NaN [static], [constexpr]</h3>
<p>True if the type has a representation for a signaling Not a Number.</p> <h3>bool std::__numeric_limits_base::is_bounded [static], [constexpr]</h3>
<p>True if the set of values representable by the type is finite. All built-in types are bounded, this member would be false for arbitrary precision types.</p> <h3>bool std::__numeric_limits_base::is_exact [static], [constexpr]</h3>
<p>True if the type uses an exact representation. All integer types are exact, but not all exact types are integer. For example, rational and fixed-exponent representations are exact but not integer.</p> <h3>bool std::__numeric_limits_base::is_iec559 [static], [constexpr]</h3>
<p>True if-and-only-if the type adheres to the IEC 559 standard, also known as IEEE 754. (Only makes sense for floating point types.)</p> <h3>bool std::__numeric_limits_base::is_integer [static], [constexpr]</h3>
<p>True if the type is integer.</p> <h3>bool std::__numeric_limits_base::is_modulo [static], [constexpr]</h3>
<p>True if the type is <i>modulo</i>. A type is modulo if, for any operation involving +, -, or * on values of that type whose result would fall outside the range [min(),max()], the value returned differs from the true value by an integer multiple of max() - min() + 1. On most machines, this is false for floating types, true for unsigned integers, and true for signed integers. See PR22200 about signed integers.</p> <h3>bool std::__numeric_limits_base::is_signed [static], [constexpr]</h3>
<p>True if the type is signed.</p> <h3>bool std::__numeric_limits_base::is_specialized [static], [constexpr]</h3>
<p>This will be true for all fundamental types (which have specializations), and false for everything else.</p> <h3>int std::__numeric_limits_base::max_digits10 [static], [constexpr]</h3>
<p>The number of base 10 digits required to ensure that values which differ are always differentiated.</p> <h3>int std::__numeric_limits_base::max_exponent [static], [constexpr]</h3>
<p>The maximum positive integer such that radix raised to the power of (one less than that integer) is a representable finite floating point number.</p> <h3>int std::__numeric_limits_base::max_exponent10 [static], [constexpr]</h3>
<p>The maximum positive integer such that 10 raised to that power is in the range of representable finite floating point numbers.</p> <h3>int std::__numeric_limits_base::min_exponent [static], [constexpr]</h3>
<p>The minimum negative integer such that radix raised to the power of (one less than that integer) is a normalized floating point number.</p> <h3>int std::__numeric_limits_base::min_exponent10 [static], [constexpr]</h3>
<p>The minimum negative integer such that 10 raised to that power is in the range of normalized floating point numbers.</p> <h3>int std::__numeric_limits_base::radix [static], [constexpr]</h3>
<p>For integer types, specifies the base of the representation. For floating types, specifies the base of the exponent representation.</p> <h3><b>float_round_style</b> std::__numeric_limits_base::round_style [static], [constexpr]</h3>
<p>See std::float_round_style for more information. This is only meaningful for floating types; integer types will all be round_toward_zero.</p> <h3>bool std::__numeric_limits_base::tinyness_before [static], [constexpr]</h3>
<p>True if tininess is detected before rounding. (see IEC 559)</p> <h3>bool std::__numeric_limits_base::traps [static], [constexpr]</h3>
<p>True if trapping is implemented for this type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
