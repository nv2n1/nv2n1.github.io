---
title: "integer(3)"
name: "integer"
section: "3"
letter: "i"
url: "/docs/linux/man/3-integer/"
description: "integer – Perl pragma to use integer arithmetic instead of floating point"
---

<p>integer – Perl pragma to use integer arithmetic instead of floating point</p> <h2>SYNOPSIS</h2>
<pre><code>    use integer;
    $x = 10/3;
    # $x is now 3, not 3.33333333333333333</code></pre><h2>DESCRIPTION</h2>
<p>This tells the compiler to use integer operations from here to the end of the enclosing BLOCK. On many machines, this doesn't matter a great deal for most computations, but on those without floating point hardware, it can make a big difference in performance.</p>
<p>Note that this only affects how most of the arithmetic and relational <b>operators</b> handle their operands and results, and <b>not</b> how all numbers everywhere are treated. Specifically, &quot;use integer;&quot; has the effect that before computing the results of the arithmetic operators (+, -, *, /, %, +=, -=, *=, /=, %=, and unary minus), the comparison operators (&lt;, &lt;=, &gt;, &gt;=, ==, !=, &lt;=&gt;), and the bitwise operators (|, &amp;, ^, &lt;&lt;, &gt;&gt;, |=, &amp;=, ^=, &lt;&lt;=, &gt;&gt;=), the operands have their fractional portions truncated (or floored), and the result will have its fractional portion truncated as well. In addition, the range of operands and results is restricted to that of familiar two's complement integers, i.e., -(2**31) .. (2**31-1) on 32-bit architectures, and -(2**63) .. (2**63-1) on 64-bit architectures. For example, this code</p>

<pre>    use integer;
    $x = 5.8;
    $y = 2.5;
    $z = 2.7;
    $a = 2**31 - 1;  # Largest positive integer on 32-bit machines
    $, = &quot;, &quot;;
    print $x, -$x, $x+$y, $x-$y, $x/$y, $x*$y, $y==$z, $a, $a+1;
</pre>
<p>will print: 5.8, -5, 7, 3, 2, 10, 1, 2147483647, -2147483648</p>
<p>Note that $x is still printed as having its true non-integer value of 5.8 since it wasn't operated on. And note too the wrap-around from the largest positive integer to the largest negative one. Also, arguments passed to functions and the values returned by them are <b>not</b> affected by &quot;use integer;&quot;. E.g.,</p>

<pre>    srand(1.5);
    $, = &quot;, &quot;;
    print sin(.5), cos(.5), atan2(1,2), sqrt(2), rand(10);
</pre>
<p>will give the same result with or without &quot;use integer;&quot; The power operator &quot;**&quot; is also not affected, so that 2 ** .5 is always the square root of 2. Now, it so happens that the pre- and post- increment and decrement operators, ++ and --, are not affected by &quot;use integer;&quot; either. Some may rightly consider this to be a bug -- but at least it's a long-standing one.</p>
<p>Finally, &quot;use integer;&quot; also has an additional affect on the bitwise operators. Normally, the operands and results are treated as <b>unsigned</b> integers, but with &quot;use integer;&quot; the operands and results are <b>signed</b>. This means, among other things, that ~0 is -1, and -2 &amp; -5 is -6.</p>
<p>Internally, native integer arithmetic (as provided by your C compiler) is used. This means that Perl's own semantics for arithmetic operations may not be preserved. One common source of trouble is the modulus of negative numbers, which Perl does one way, but your hardware may do another.</p>

<pre>    % perl -le 'print (4 % -3)'
    -2
    % perl -Minteger -le 'print (4 % -3)'
    1
</pre>
<p>See &quot;Pragmatic Modules&quot; in perlmodlib, &quot;Integer Arithmetic&quot; in perlop</p>
