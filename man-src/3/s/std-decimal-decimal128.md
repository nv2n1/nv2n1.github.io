---
title: "std::decimal::decimal128(3)"
name: "std-decimal-decimal128"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-decimal-decimal128/"
description: "std::decimal::decimal128 – 3.2.4 Class decimal128."
---

<p>std::decimal::decimal128 – 3.2.4 Class decimal128.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;decimal&gt;</code></pre><h3>Public Types</h3><pre><code>typedef float __decfloat128</code></pre><h3>Public Member Functions</h3><pre><code>decimal128 (__decfloat128 __z)
Conforming extension: Conversion from scalar decimal type. decimal128 (decimal32 d32)
decimal128 (decimal64 d64)
decimal128 (double __r)
decimal128 (float __r)
decimal128 (int __z)
decimal128 (long __z)
decimal128 (long double __r)
decimal128 (long long __z)
decimal128 (unsigned int __z)
decimal128 (unsigned long __z)
decimal128 (unsigned long long __z)
__decfloat128 __getval (void)
void __setval (__decfloat128 __x)
operator long long () const
decimal128 &amp; operator*= (decimal128 __rhs)
decimal128 &amp; operator*= (decimal32 __rhs)
decimal128 &amp; operator*= (decimal64 __rhs)
decimal128 &amp; operator*= (int __rhs)
decimal128 &amp; operator*= (long __rhs)
decimal128 &amp; operator*= (long long __rhs)
decimal128 &amp; operator*= (unsigned int __rhs)
decimal128 &amp; operator*= (unsigned long __rhs)
decimal128 &amp; operator*= (unsigned long long __rhs)
decimal128 &amp; operator++ ()
decimal128 operator++ (int)
decimal128 &amp; operator+= (decimal128 __rhs)
decimal128 &amp; operator+= (decimal32 __rhs)
decimal128 &amp; operator+= (decimal64 __rhs)
decimal128 &amp; operator+= (int __rhs)
decimal128 &amp; operator+= (long __rhs)
decimal128 &amp; operator+= (long long __rhs)
decimal128 &amp; operator+= (unsigned int __rhs)
decimal128 &amp; operator+= (unsigned long __rhs)
decimal128 &amp; operator+= (unsigned long long __rhs)
decimal128 &amp; operator-- ()
decimal128 operator-- (int)
decimal128 &amp; operator-= (decimal128 __rhs)
decimal128 &amp; operator-= (decimal32 __rhs)
decimal128 &amp; operator-= (decimal64 __rhs)
decimal128 &amp; operator-= (int __rhs)
decimal128 &amp; operator-= (long __rhs)
decimal128 &amp; operator-= (long long __rhs)
decimal128 &amp; operator-= (unsigned int __rhs)
decimal128 &amp; operator-= (unsigned long __rhs)
decimal128 &amp; operator-= (unsigned long long __rhs)
decimal128 &amp; operator/= (decimal128 __rhs)
decimal128 &amp; operator/= (decimal32 __rhs)
decimal128 &amp; operator/= (decimal64 __rhs)
decimal128 &amp; operator/= (int __rhs)
decimal128 &amp; operator/= (long __rhs)
decimal128 &amp; operator/= (long long __rhs)
decimal128 &amp; operator/= (unsigned int __rhs)
decimal128 &amp; operator/= (unsigned long __rhs)
decimal128 &amp; operator/= (unsigned long long __rhs)</code></pre><h2>Detailed Description</h2>
<p>3.2.4 Class decimal128.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::decimal::decimal128::decimal128 (__decfloat128 __z) [inline]</h3>
<p>Conforming extension: Conversion from scalar decimal type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
