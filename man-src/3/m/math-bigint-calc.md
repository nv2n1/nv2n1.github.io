---
title: "Math::BigInt::Calc(3)"
name: "math-bigint-calc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigint-calc/"
description: "Math::BigInt::Calc – pure Perl module to support Math::BigInt"
---

<p>Math::BigInt::Calc – pure Perl module to support Math::BigInt</p> <h2>SYNOPSIS</h2>
<pre><code>    # to use it with Math::BigInt
    use Math::BigInt lib =&gt; 'Calc';
    # to use it with Math::BigFloat
    use Math::BigFloat lib =&gt; 'Calc';
    # to use it with Math::BigRat
    use Math::BigRat lib =&gt; 'Calc';
    # explicitly set base length and whether to "use integer"
    use Math::BigInt::Calc base_len =&gt; 4, use_int =&gt; 1;
    use Math::BigInt lib =&gt; 'Calc';</code></pre><h2>DESCRIPTION</h2>
<p>Math::BigInt::Calc inherits from Math::BigInt::Lib.</p>
<p>In this library, the numbers are represented interenally in base B = 10**N, where N is the largest possible integer that does not cause overflow in the intermediate computations. The base B elements are stored in an array, with the least significant element stored in array element zero. There are no leading zero elements, except a single zero element when the number is zero. For instance, if B = 10000, the number 1234567890 is represented internally as [7890, 3456, 12].</p> <h2>OPTIONS</h2>
<p>When the module is loaded, it computes the maximum exponent, i.e., power of 10, that can be used with and without &quot;use integer&quot; in the computations. The default is to use this maximum exponent. If the combination of the 'base_len' value and the 'use_int' value exceeds the maximum value, an error is thrown.</p>
<dl> 
<dt>base_len</dt> 
<dd>The base length can be specified explicitly with the 'base_len' option. The value must be a positive integer.  <pre>    use Math::BigInt::Calc base_len =&gt; 4;  # use 10000 as internal base
    </pre> </dd> 
<dt>use_int</dt> 
<dd>This option is used to specify whether &quot;use integer&quot; should be used in the internal computations. The value is interpreted as a boolean value, so use 0 or &quot;&quot; for false and anything else for true. If the 'base_len' is not specified together with 'use_int', the current value for the base length is used.  <pre>    use Math::BigInt::Calc use_int =&gt; 1;   # use &quot;use integer&quot; internally
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>This overview constains only the methods that are specific to &quot;Math::BigInt::Calc&quot;. For the other methods, see Math::BigInt::Lib.</p>
<dl> 
<dt><b>_base_len()</b></dt> 
<dd>Specify the desired base length and whether to enable &quot;use integer&quot; in the computations.  <pre>    Math::BigInt::Calc -&gt; _base_len($base_len, $use_int);
    </pre> <p>Note that it is better to specify the base length and whether to use integers as options when the module is loaded, for example like this</p>  <pre>    use Math::BigInt::Calc base_len =&gt; 6, use_int =&gt; 1;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::BigInt::Lib for a description of the API.</p>
<p>Alternative libraries Math::BigInt::FastCalc, Math::BigInt::GMP, Math::BigInt::Pari, Math::BigInt::GMPz, and Math::BigInt::BitVect.</p>
<p>Some of the modules that use these libraries Math::BigInt, Math::BigFloat, and Math::BigRat.</p>
