---
title: "Math::BigInt::Lib(3)"
name: "math-bigint-lib"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigint-lib/"
description: "Math::BigInt::Lib – virtual parent class for Math::BigInt libraries"
---

<p>Math::BigInt::Lib – virtual parent class for Math::BigInt libraries</p> <h2>SYNOPSIS</h2>
<pre><code>    # In the backend library for Math::BigInt et al.
    package Math::BigInt::MyBackend;
    use Math::BigInt::Lib;
    our @ISA = qw&lt; Math::BigInt::Lib &gt;;
    sub _new { ... }
    sub _str { ... }
    sub _add { ... }
    str _sub { ... }
    ...
    # In your main program.
    use Math::BigInt lib =&gt; 'MyBackend';</code></pre><h2>DESCRIPTION</h2>
<p>This module provides support for big integer calculations. It is not intended to be used directly, but rather as a parent class for backend libraries used by Math::BigInt, Math::BigFloat, Math::BigRat, and related modules.</p>
<p>Other backend libraries include Math::BigInt::Calc, Math::BigInt::FastCalc, Math::BigInt::GMP, and Math::BigInt::Pari.</p>
<p>In order to allow for multiple big integer libraries, Math::BigInt was rewritten to use a plug-in library for core math routines. Any module which conforms to the API can be used by Math::BigInt by using this in your program:</p>

<pre>        use Math::BigInt lib =&gt; 'libname';
</pre>
<p>'libname' is either the long name, like 'Math::BigInt::Pari', or only the short version, like 'Pari'.</p> <h3>General Notes</h3>
<p>A library only needs to deal with unsigned big integers. Testing of input parameter validity is done by the caller, so there is no need to worry about underflow (e.g., in _sub() and _dec()) or about division by zero (e.g., in _div() and _mod())) or similar cases.</p>
<p>Some libraries use methods that don't modify their argument, and some libraries don't even use objects, but rather unblessed references. Because of this, liberary methods are always called as class methods, not instance methods:</p>

<pre>    $x = Class -&gt; method($x, $y);     # like this
    $x = $x -&gt; method($y);            # not like this ...
    $x -&gt; method($y);                 # ... or like this
</pre>
<p>And with boolean methods</p>

<pre>    $bool = Class -&gt; method($x, $y);  # like this
    $bool = $x -&gt; method($y);         # not like this
</pre>
<p>Return values are always objects, strings, Perl scalars, or true/false for comparison routines.</p>
<p><i>API version</i></p>
<dl> 
<dt>CLASS-&gt;<b>api_version()</b></dt> 
<dd>This method is no longer used and can be omitted. Methods that are not implemented by a subclass will be inherited from this class.</dd>
</dl>
<p><i>Constructors</i></p>
<p>The following methods are mandatory: <b>_new()</b>, <b>_str()</b>, <b>_add()</b>, and <b>_sub()</b>. However, computations will be very slow without <b>_mul()</b> and <b>_div()</b>.</p>
<dl> 
<dt>CLASS-&gt;_new(STR)</dt> 
<dd>Convert a string representing an unsigned decimal number to an object representing the same number. The input is normalized, i.e., it matches &quot;^(0|[1-9]\d*)$&quot;.</dd> 
<dt>CLASS-&gt;<b>_zero()</b></dt> 
<dd>Return an object representing the number zero.</dd> 
<dt>CLASS-&gt;<b>_one()</b></dt> 
<dd>Return an object representing the number one.</dd> 
<dt>CLASS-&gt;<b>_two()</b></dt> 
<dd>Return an object representing the number two.</dd> 
<dt>CLASS-&gt;<b>_ten()</b></dt> 
<dd>Return an object representing the number ten.</dd> 
<dt>CLASS-&gt;_from_bin(STR)</dt> 
<dd>Return an object given a string representing a binary number. The input has a '0b' prefix and matches the regular expression &quot;^0[bB](0|1[01]*)$&quot;.</dd> 
<dt>CLASS-&gt;_from_oct(STR)</dt> 
<dd>Return an object given a string representing an octal number. The input has a '0' prefix and matches the regular expression &quot;^0[1-7]*$&quot;.</dd> 
<dt>CLASS-&gt;_from_hex(STR)</dt> 
<dd>Return an object given a string representing a hexadecimal number. The input has a '0x' prefix and matches the regular expression &quot;^0x(0|[1-9a-fA-F][\da-fA-F]*)$&quot;.</dd> 
<dt>CLASS-&gt;_from_bytes(STR)</dt> 
<dd>Returns an object given a byte string representing the number. The byte string is in big endian byte order, so the two-byte input string &quot;\x01\x00&quot; should give an output value representing the number 256.</dd> 
<dt>CLASS-&gt;_from_base(STR, BASE, COLLSEQ)</dt> 
<dd>Returns an object given a string STR, a base BASE, and a collation sequence COLLSEQ. Each character in STR represents a numerical value identical to the character's position in COLLSEQ. All characters in STR must be present in COLLSEQ. <p>If BASE is less than or equal to 94, and a collation sequence is not specified, the following default collation sequence is used. It contains of all the 94 printable ASCII characters except space/blank:</p>  <pre>    0123456789                  # ASCII  48 to  57
    ABCDEFGHIJKLMNOPQRSTUVWXYZ  # ASCII  65 to  90
    abcdefghijklmnopqrstuvwxyz  # ASCII  97 to 122
    !&quot;#$%&amp;'()*+,-./             # ASCII  33 to  47
    :;&lt;=&gt;?@                     # ASCII  58 to  64
    [\]^_`                      # ASCII  91 to  96
    {|}~                        # ASCII 123 to 126
    </pre> <p>If the default collation sequence is used, and the BASE is less than or equal to 36, the letter case in STR is ignored.</p> <p>For instance, with base 3 and collation sequence &quot;-/|&quot;, the character &quot;-&quot; represents 0, &quot;/&quot; represents 1, and &quot;|&quot; represents 2. So if STR is &quot;/|-&quot;, the output is 1 * 3**2 + 2 * 3**1 + 0 * 3**0 = 15.</p> <p>The following examples show standard binary, octal, decimal, and hexadecimal conversion. All examples return 250.</p>  <pre>    $x = $class -&gt; _from_base(&quot;11111010&quot;, 2)
    $x = $class -&gt; _from_base(&quot;372&quot;, 8)
    $x = $class -&gt; _from_base(&quot;250&quot;, 10)
    $x = $class -&gt; _from_base(&quot;FA&quot;, 16)
    </pre> <p>Some more examples, all returning 250:</p>  <pre>    $x = $class -&gt; _from_base(&quot;100021&quot;, 3)
    $x = $class -&gt; _from_base(&quot;3322&quot;, 4)
    $x = $class -&gt; _from_base(&quot;2000&quot;, 5)
    $x = $class -&gt; _from_base(&quot;caaa&quot;, 5, &quot;abcde&quot;)
    $x = $class -&gt; _from_base(&quot;42&quot;, 62)
    $x = $class -&gt; _from_base(&quot;2!&quot;, 94)
    </pre> </dd> 
<dt>CLASS-&gt;_from_base_num(ARRAY, BASE)</dt> 
<dd>Returns an object given an array of values and a base. This method is equivalent to _from_base(), but works on numbers in an array rather than characters in a string. Unlike _from_base(), all input values may be arbitrarily large.  <pre>    $x = $class -&gt; _from_base_num([1, 1, 0, 1], 2)    # $x is 13
    $x = $class -&gt; _from_base_num([3, 125, 39], 128)  # $x is 65191
    </pre> </dd>
</dl>
<p><i>Mathematical functions</i></p>
<dl> 
<dt>CLASS-&gt;_add(OBJ1, OBJ2)</dt> 
<dd>Addition. Returns the result of adding OBJ2 to OBJ1.</dd> 
<dt>CLASS-&gt;_mul(OBJ1, OBJ2)</dt> 
<dd>Multiplication. Returns the result of multiplying OBJ2 and OBJ1.</dd> 
<dt>CLASS-&gt;_div(OBJ1, OBJ2)</dt> 
<dd>Division. In scalar context, returns the quotient after dividing OBJ1 by OBJ2 and truncating the result to an integer. In list context, return the quotient and the remainder.</dd> 
<dt>CLASS-&gt;_sub(OBJ1, OBJ2, FLAG)</dt> 
 
<dt>CLASS-&gt;_sub(OBJ1, OBJ2)</dt> 
<dd>Subtraction. Returns the result of subtracting OBJ2 by OBJ1. If &quot;flag&quot; is false or omitted, OBJ1 might be modified. If &quot;flag&quot; is true, OBJ2 might be modified.</dd> 
<dt>CLASS-&gt;_sadd(OBJ1, SIGN1, OBJ2, SIGN2)</dt> 
<dd>Signed addition. Returns the result of adding OBJ2 with sign SIGN2 to OBJ1 with sign SIGN1.  <pre>    ($obj3, $sign3) = $class -&gt; _sadd($obj1, $sign1, $obj2, $sign2);
    </pre> </dd> 
<dt>CLASS-&gt;_ssub(OBJ1, SIGN1, OBJ2, SIGN2)</dt> 
<dd>Signed subtraction. Returns the result of subtracting OBJ2 with sign SIGN2 to OBJ1 with sign SIGN1.  <pre>    ($obj3, $sign3) = $class -&gt; _sadd($obj1, $sign1, $obj2, $sign2);
    </pre> </dd> 
<dt>CLASS-&gt;_dec(OBJ)</dt> 
<dd>Returns the result after decrementing OBJ by one.</dd> 
<dt>CLASS-&gt;_inc(OBJ)</dt> 
<dd>Returns the result after incrementing OBJ by one.</dd> 
<dt>CLASS-&gt;_mod(OBJ1, OBJ2)</dt> 
<dd>Returns OBJ1 modulo OBJ2, i.e., the remainder after dividing OBJ1 by OBJ2.</dd> 
<dt>CLASS-&gt;_sqrt(OBJ)</dt> 
<dd>Returns the square root of OBJ, truncated to an integer.</dd> 
<dt>CLASS-&gt;_root(OBJ, N)</dt> 
<dd>Returns the Nth root of OBJ, truncated to an integer.</dd> 
<dt>CLASS-&gt;_fac(OBJ)</dt> 
<dd>Returns the factorial of OBJ, i.e., the product of all positive integers up to and including OBJ.</dd> 
<dt>CLASS-&gt;_dfac(OBJ)</dt> 
<dd>Returns the double factorial of OBJ. If OBJ is an even integer, returns the product of all positive, even integers up to and including OBJ, i.e., 2*4*6*...*OBJ. If OBJ is an odd integer, returns the product of all positive, odd integers, i.e., 1*3*5*...*OBJ.</dd> 
<dt>CLASS-&gt;_pow(OBJ1, OBJ2)</dt> 
<dd>Returns OBJ1 raised to the power of OBJ2. By convention, 0**0 = 1.</dd> 
<dt>CLASS-&gt;_modinv(OBJ1, OBJ2)</dt> 
<dd>Returns the modular multiplicative inverse, i.e., return OBJ3 so that  <pre>    (OBJ3 * OBJ1) % OBJ2 = 1 % OBJ2
    </pre> <p>The result is returned as two arguments. If the modular multiplicative inverse does not exist, both arguments are undefined. Otherwise, the arguments are a number (object) and its sign (&quot;+&quot; or &quot;-&quot;).</p> <p>The output value, with its sign, must either be a positive value in the range 1,2,...,OBJ2-1 or the same value subtracted OBJ2. For instance, if the input arguments are objects representing the numbers 7 and 5, the method must either return an object representing the number 3 and a &quot;+&quot; sign, since (3*7) % 5 = 1 % 5, or an object representing the number 2 and a &quot;-&quot; sign, since (-2*7) % 5 = 1 % 5.</p> </dd> 
<dt>CLASS-&gt;_modpow(OBJ1, OBJ2, OBJ3)</dt> 
<dd>Returns the modular exponentiation, i.e., (OBJ1 ** OBJ2) % OBJ3.</dd> 
<dt>CLASS-&gt;_rsft(OBJ, N, B)</dt> 
<dd>Returns the result after shifting OBJ N digits to thee right in base B. This is equivalent to performing integer division by B**N and discarding the remainder, except that it might be much faster. <p>For instance, if the object $obj represents the hexadecimal number 0xabcde, then &quot;_rsft($obj, 2, 16)&quot; returns an object representing the number 0xabc. The &quot;remainer&quot;, 0xde, is discarded and not returned.</p> </dd> 
<dt>CLASS-&gt;_lsft(OBJ, N, B)</dt> 
<dd>Returns the result after shifting OBJ N digits to the left in base B. This is equivalent to multiplying by B**N, except that it might be much faster.</dd> 
<dt>CLASS-&gt;_log_int(OBJ, B)</dt> 
<dd>Returns the logarithm of OBJ to base BASE truncted to an integer. This method has two output arguments, the OBJECT and a STATUS. The STATUS is Perl scalar; it is 1 if OBJ is the exact result, 0 if the result was truncted to give OBJ, and undef if it is unknown whether OBJ is the exact result.</dd> 
<dt>CLASS-&gt;_ilog2(OBJ)</dt> 
<dd>Returns the base 2 logarithm of OBJ rounded downwards to the nearest integer, i.e., &quot;int(log2(OBJ))&quot;. In list context, this method returns two output arguments, the OBJECT and a STATUS. The STATUS is Perl scalar; it is 1 if OBJ is the exact result, 0 if the result was truncted to give OBJ, and undef if it is unknown whether OBJ is the exact result. <p>This method is equivalent to the more general method <b>_log_int()</b> when it is used with base 2 argument, but <b>_ilog2()</b> method might be faster.</p> </dd> 
<dt>CLASS-&gt;_ilog10(OBJ)</dt> 
<dd>Returns the base 10 logarithm of OBJ rounded downwards to the nearest integer, i.e., &quot;int(log2(OBJ))&quot;. In list context, this method returns two output arguments, the OBJECT and a STATUS. The STATUS is Perl scalar; it is 1 if OBJ is the exact result, 0 if the result was truncted to give OBJ, and undef if it is unknown whether OBJ is the exact result. <p>This method is equivalent to the more general method <b>_log_int()</b> when it is used with base 10 argument, but <b>_ilog10()</b> method might be faster.</p> <p>Also, the output from <b>_ilog10()</b> is always 1 smaller than the output from <b>_len()</b>.</p> </dd> 
<dt>CLASS-&gt;_clog2(OBJ)</dt> 
<dd>Returns the base 2 logarithm of OBJ rounded upwards to the nearest integer, i.e., &quot;ceil(log2(OBJ))&quot;. In list context, this method returns two output arguments, the OBJECT and a STATUS. The STATUS is Perl scalar; it is 1 if OBJ is the exact result, 0 if the result was truncted to give OBJ, and undef if it is unknown whether OBJ is the exact result.</dd> 
<dt>CLASS-&gt;_clog10(OBJ)</dt> 
<dd>Returns the base 10 logarithm of OBJ rounded upnwards to the nearest integer, i.e., &quot;ceil(log2(OBJ))&quot;. In list context, this method returns two output arguments, the OBJECT and a STATUS. The STATUS is Perl scalar; it is 1 if OBJ is the exact result, 0 if the result was truncted to give OBJ, and undef if it is unknown whether OBJ is the exact result.</dd> 
<dt>CLASS-&gt;_gcd(OBJ1, OBJ2)</dt> 
<dd>Returns the greatest common divisor of OBJ1 and OBJ2.</dd> 
<dt>CLASS-&gt;_lcm(OBJ1, OBJ2)</dt> 
<dd>Return the least common multiple of OBJ1 and OBJ2.</dd> 
<dt>CLASS-&gt;_fib(OBJ)</dt> 
<dd>In scalar context, returns the nth Fibonacci number: <b>_fib</b>(0) returns 0, <b>_fib</b>(1) returns 1, <b>_fib</b>(2) returns 1, <b>_fib</b>(3) returns 2 etc. In list context, returns the Fibonacci numbers from F(0) to F(n): 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...</dd> 
<dt>CLASS-&gt;_lucas(OBJ)</dt> 
<dd>In scalar context, returns the nth Lucas number: <b>_lucas</b>(0) returns 2, <b>_lucas</b>(1) returns 1, <b>_lucas</b>(2) returns 3, etc. In list context, returns the Lucas numbers from L(0) to L(n): 2, 1, 3, 4, 7, 11, 18, 29,47, 76, ...</dd>
</dl>
<p><i>Bitwise operators</i></p>
<dl> 
<dt>CLASS-&gt;_and(OBJ1, OBJ2)</dt> 
<dd>Returns bitwise and.</dd> 
<dt>CLASS-&gt;_or(OBJ1, OBJ2)</dt> 
<dd>Returns bitwise or.</dd> 
<dt>CLASS-&gt;_xor(OBJ1, OBJ2)</dt> 
<dd>Returns bitwise exclusive or.</dd> 
<dt>CLASS-&gt;_sand(OBJ1, OBJ2, SIGN1, SIGN2)</dt> 
<dd>Returns bitwise signed and.</dd> 
<dt>CLASS-&gt;_sor(OBJ1, OBJ2, SIGN1, SIGN2)</dt> 
<dd>Returns bitwise signed or.</dd> 
<dt>CLASS-&gt;_sxor(OBJ1, OBJ2, SIGN1, SIGN2)</dt> 
<dd>Returns bitwise signed exclusive or.</dd>
</dl>
<p><i>Boolean operators</i></p>
<dl> 
<dt>CLASS-&gt;_is_zero(OBJ)</dt> 
<dd>Returns a true value if OBJ is zero, and false value otherwise.</dd> 
<dt>CLASS-&gt;_is_one(OBJ)</dt> 
<dd>Returns a true value if OBJ is one, and false value otherwise.</dd> 
<dt>CLASS-&gt;_is_two(OBJ)</dt> 
<dd>Returns a true value if OBJ is two, and false value otherwise.</dd> 
<dt>CLASS-&gt;_is_ten(OBJ)</dt> 
<dd>Returns a true value if OBJ is ten, and false value otherwise.</dd> 
<dt>CLASS-&gt;_is_even(OBJ)</dt> 
<dd>Return a true value if OBJ is an even integer, and a false value otherwise.</dd> 
<dt>CLASS-&gt;_is_odd(OBJ)</dt> 
<dd>Return a true value if OBJ is an even integer, and a false value otherwise.</dd> 
<dt>CLASS-&gt;_acmp(OBJ1, OBJ2)</dt> 
<dd>Compare OBJ1 and OBJ2 and return -1, 0, or 1, if OBJ1 is numerically less than, equal to, or larger than OBJ2, respectively.</dd> 
<dt>CLASS-&gt;_scmp(OBJ1, SIGN1, OBJ2, SIGN2)</dt> 
<dd>Compare OBJ1 and OBJ2 and return -1, 0, or 1, if OBJ1 is numerically less than, equal to, or larger than OBJ2, respectively.</dd>
</dl>
<p><i>String conversion</i></p>
<dl> 
<dt>CLASS-&gt;_str(OBJ)</dt> 
<dd>Returns a string representing OBJ in decimal notation. The returned string should have no leading zeros, i.e., it should match &quot;^(0|[1-9]\d*)$&quot;.</dd> 
<dt>CLASS-&gt;_to_bin(OBJ)</dt> 
<dd>Returns the binary string representation of OBJ.</dd> 
<dt>CLASS-&gt;_to_oct(OBJ)</dt> 
<dd>Returns the octal string representation of the number.</dd> 
<dt>CLASS-&gt;_to_hex(OBJ)</dt> 
<dd>Returns the hexadecimal string representation of the number.</dd> 
<dt>CLASS-&gt;_to_bytes(OBJ)</dt> 
<dd>Returns a byte string representation of OBJ. The byte string is in big endian byte order, so if OBJ represents the number 256, the output should be the two-byte string &quot;\x01\x00&quot;.</dd> 
<dt>CLASS-&gt;_to_base(OBJ, BASE, COLLSEQ)</dt> 
<dd>Returns a string representation of OBJ in base BASE with collation sequence COLLSEQ.  <pre>    $val = $class -&gt; _new(&quot;210&quot;);
    $str = $class -&gt; _to_base($val, 10, &quot;xyz&quot;)  # $str is &quot;zyx&quot;
    $val = $class -&gt; _new(&quot;32&quot;);
    $str = $class -&gt; _to_base($val, 2, &quot;-|&quot;)  # $str is &quot;|-----&quot;
    </pre> <p>See <b>_from_base()</b> for more information.</p> </dd> 
<dt>CLASS-&gt;_to_base_num(OBJ, BASE)</dt> 
<dd>Converts the given number to the given base. This method is equivalent to _to_base(), but returns numbers in an array rather than characters in a string. In the output, the first element is the most significant. Unlike _to_base(), all input values may be arbitrarily large.  <pre>    $x = $class -&gt; _to_base_num(13, 2)        # $x is [1, 1, 0, 1]
    $x = $class -&gt; _to_base_num(65191, 128)   # $x is [3, 125, 39]
    </pre> </dd> 
<dt>CLASS-&gt;_as_bin(OBJ)</dt> 
<dd>Like _to_bin() but with a '0b' prefix.</dd> 
<dt>CLASS-&gt;_as_oct(OBJ)</dt> 
<dd>Like _to_oct() but with a '0' prefix.</dd> 
<dt>CLASS-&gt;_as_hex(OBJ)</dt> 
<dd>Like _to_hex() but with a '0x' prefix.</dd> 
<dt>CLASS-&gt;_as_bytes(OBJ)</dt> 
<dd>This is an alias to _to_bytes().</dd>
</dl>
<p><i>Numeric conversion</i></p>
<dl> 
<dt>CLASS-&gt;_num(OBJ)</dt> 
<dd>Returns a Perl scalar number representing the number OBJ as close as possible. Since Perl scalars have limited precision, the returned value might not be exactly the same as OBJ.</dd>
</dl>
<p><i>Miscellaneous</i></p>
<dl> 
<dt>CLASS-&gt;_copy(OBJ)</dt> 
<dd>Returns a true copy OBJ.</dd> 
<dt>CLASS-&gt;_len(OBJ)</dt> 
<dd>Returns the number of the decimal digits in OBJ. The output is a Perl scalar.</dd> 
<dt>CLASS-&gt;_zeros(OBJ)</dt> 
<dd>Returns the number of trailing decimal zeros. The output is a Perl scalar. The number zero has no trailing decimal zeros.</dd> 
<dt>CLASS-&gt;_digit(OBJ, N)</dt> 
<dd>Returns the Nth digit in OBJ as a Perl scalar. N is a Perl scalar, where zero refers to the rightmost (least significant) digit, and negative values count from the left (most significant digit). If $obj represents the number 123, then  <pre>    CLASS-&gt;_digit($obj,  0)     # returns 3
    CLASS-&gt;_digit($obj,  1)     # returns 2
    CLASS-&gt;_digit($obj,  2)     # returns 1
    CLASS-&gt;_digit($obj, -1)     # returns 1
    </pre> </dd> 
<dt>CLASS-&gt;_digitsum(OBJ)</dt> 
<dd>Returns the sum of the base 10 digits.</dd> 
<dt>CLASS-&gt;_check(OBJ)</dt> 
<dd>Returns true if the object is invalid and false otherwise. Preferably, the true value is a string describing the problem with the object. This is a check routine to test the internal state of the object for corruption.</dd> 
<dt>CLASS-&gt;_set(OBJ)</dt> 
<dd>xxx</dd>
</dl> <h3>API version 2</h3>
<p>The following methods are required for an API version of 2 or greater.</p>
<p><i>Constructors</i></p>
<dl> 
<dt>CLASS-&gt;_1ex(N)</dt> 
<dd>Return an object representing the number 10**N where N &gt;= 0 is a Perl scalar.</dd>
</dl>
<p><i>Mathematical functions</i></p>
<dl> 
<dt>CLASS-&gt;_nok(OBJ1, OBJ2)</dt> 
<dd>Return the binomial coefficient OBJ1 over OBJ1.</dd>
</dl>
<p><i>Miscellaneous</i></p>
<dl> 
<dt>CLASS-&gt;_alen(OBJ)</dt> 
<dd>Return the approximate number of decimal digits of the object. The output is a Perl scalar.</dd>
</dl> <h2>WRAP YOUR OWN</h2>
<p>If you want to port your own favourite C library for big numbers to the Math::BigInt interface, you can take any of the already existing modules as a rough guideline. You should really wrap up the latest Math::BigInt and Math::BigFloat testsuites with your module, and replace in them any of the following:</p>

<pre>        use Math::BigInt;
</pre>
<p>by this:</p>

<pre>        use Math::BigInt lib =&gt; 'yourlib';
</pre>
<p>This way you ensure that your library really works 100% within Math::BigInt.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-math-bigint at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=Math-BigInt&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Math::BigInt::Calc
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub Source Repository <p>&lt;https://github.com/pjacklam/p5-Math-BigInt&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Math-BigInt&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Math-BigInt&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=Math-BigInt&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Peter John Acklam, &lt;pjacklam@gmail.com&gt;</p>
<p>Code and documentation based on the Math::BigInt::Calc module by Tels &lt;nospam-abuse@bloodgate.com&gt;</p> <h2>SEE ALSO</h2>
<p>Math::BigInt, Math::BigInt::Calc, Math::BigInt::GMP, Math::BigInt::FastCalc and Math::BigInt::Pari.</p>
