---
title: "Math::BigFloat(3)"
name: "math-bigfloat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigfloat/"
description: "Math::BigFloat – arbitrary size floating point math package"
---

<p>Math::BigFloat – arbitrary size floating point math package</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::BigFloat;
  # Configuration methods (may be used as class methods and instance methods)
  Math::BigFloat-&gt;accuracy($n);       # set accuracy
  Math::BigFloat-&gt;accuracy();         # get accuracy
  Math::BigFloat-&gt;precision($n);      # set precision
  Math::BigFloat-&gt;precision();        # get precision
  Math::BigFloat-&gt;round_mode($m);     # set rounding mode, must be
                                      # 'even', 'odd', '+inf', '-inf',
                                      # 'zero', 'trunc', or 'common'
  Math::BigFloat-&gt;round_mode();       # get class rounding mode
  Math::BigFloat-&gt;div_scale($n);      # set fallback accuracy
  Math::BigFloat-&gt;div_scale();        # get fallback accuracy
  Math::BigFloat-&gt;trap_inf($b);       # trap infinities or not
  Math::BigFloat-&gt;trap_inf();         # get trap infinities status
  Math::BigFloat-&gt;trap_nan($b);       # trap NaNs or not
  Math::BigFloat-&gt;trap_nan();         # get trap NaNs status
  Math::BigFloat-&gt;config($par, $val); # set configuration parameter
  Math::BigFloat-&gt;config($par);       # get configuration parameter
  Math::BigFloat-&gt;config();           # get hash with configuration
  Math::BigFloat-&gt;config("lib");      # get name of backend library
  # Generic constructor method (always returns a new object)
  $x = Math::BigFloat-&gt;new($str);               # defaults to 0
  $x = Math::BigFloat-&gt;new('256');              # from decimal
  $x = Math::BigFloat-&gt;new('0256');             # from decimal
  $x = Math::BigFloat-&gt;new('0xcafe');           # from hexadecimal
  $x = Math::BigFloat-&gt;new('0x1.cafep+7');      # from hexadecimal
  $x = Math::BigFloat-&gt;new('0o377');            # from octal
  $x = Math::BigFloat-&gt;new('0o1.3571p+6');      # from octal
  $x = Math::BigFloat-&gt;new('0b101');            # from binary
  $x = Math::BigFloat-&gt;new('0b1.101p+3');       # from binary
  # Specific constructor methods (no prefix needed; when used as
  # instance method, the value is assigned to the invocand)
  $x = Math::BigFloat-&gt;from_dec('234');         # from decimal
  $x = Math::BigFloat-&gt;from_hex('c.afep+3');    # from hexadecimal
  $x = Math::BigFloat-&gt;from_hex('cafe');        # from hexadecimal
  $x = Math::BigFloat-&gt;from_oct('1.3267p-4');   # from octal
  $x = Math::BigFloat-&gt;from_oct('377');         # from octal
  $x = Math::BigFloat-&gt;from_bin('0b1.1001p-4'); # from binary
  $x = Math::BigFloat-&gt;from_bin('0101');        # from binary
  $x = Math::BigFloat-&gt;from_bytes($bytes);      # from byte string
  $x = Math::BigFloat-&gt;from_base('why', 36);    # from any base
  $x = Math::BigFloat-&gt;from_ieee754($b, $fmt);  # from IEEE-754 bytes
  $x = Math::BigFloat-&gt;bzero();                 # create a +0
  $x = Math::BigFloat-&gt;bone();                  # create a +1
  $x = Math::BigFloat-&gt;bone('-');               # create a -1
  $x = Math::BigFloat-&gt;binf();                  # create a +inf
  $x = Math::BigFloat-&gt;binf('-');               # create a -inf
  $x = Math::BigFloat-&gt;bnan();                  # create a Not-A-Number
  $x = Math::BigFloat-&gt;bpi();                   # returns pi
  $y = $x-&gt;copy();        # make a copy (unlike $y = $x)
  $y = $x-&gt;as_int();      # return as BigInt
  $y = $x-&gt;as_float();    # return as a Math::BigFloat
  $y = $x-&gt;as_rat();      # return as a Math::BigRat
  # Boolean methods (these don't modify the invocand)
  $x-&gt;is_zero();          # true if $x is 0
  $x-&gt;is_one();           # true if $x is +1
  $x-&gt;is_one("+");        # true if $x is +1
  $x-&gt;is_one("-");        # true if $x is -1
  $x-&gt;is_inf();           # true if $x is +inf or -inf
  $x-&gt;is_inf("+");        # true if $x is +inf
  $x-&gt;is_inf("-");        # true if $x is -inf
  $x-&gt;is_nan();           # true if $x is NaN
  $x-&gt;is_finite();        # true if -inf &lt; $x &lt; inf
  $x-&gt;is_positive();      # true if $x &gt; 0
  $x-&gt;is_pos();           # true if $x &gt; 0
  $x-&gt;is_negative();      # true if $x &lt; 0
  $x-&gt;is_neg();           # true if $x &lt; 0
  $x-&gt;is_non_positive()   # true if $x &lt;= 0
  $x-&gt;is_non_negative()   # true if $x &gt;= 0
  $x-&gt;is_odd();           # true if $x is odd
  $x-&gt;is_even();          # true if $x is even
  $x-&gt;is_int();           # true if $x is an integer
  # Comparison methods (these don't modify the invocand)
  $x-&gt;bcmp($y);           # compare numbers (undef, &lt; 0, == 0, &gt; 0)
  $x-&gt;bacmp($y);          # compare abs values (undef, &lt; 0, == 0, &gt; 0)
  $x-&gt;beq($y);            # true if $x == $y
  $x-&gt;bne($y);            # true if $x != $y
  $x-&gt;blt($y);            # true if $x &lt; $y
  $x-&gt;ble($y);            # true if $x &lt;= $y
  $x-&gt;bgt($y);            # true if $x &gt; $y
  $x-&gt;bge($y);            # true if $x &gt;= $y
  # Arithmetic methods (these modify the invocand)
  $x-&gt;bneg();             # negation
  $x-&gt;babs();             # absolute value
  $x-&gt;bsgn();             # sign function (-1, 0, 1, or NaN)
  $x-&gt;binc();             # increment $x by 1
  $x-&gt;bdec();             # decrement $x by 1
  $x-&gt;badd($y);           # addition (add $y to $x)
  $x-&gt;bsub($y);           # subtraction (subtract $y from $x)
  $x-&gt;bmul($y);           # multiplication (multiply $x by $y)
  $x-&gt;bmuladd($y, $z);    # $x = $x * $y + $z
  $x-&gt;bdiv($y);           # division (floored), set $x to quotient
  $x-&gt;bmod($y);           # modulus (x % y)
  $x-&gt;bmodinv($mod);      # modular multiplicative inverse
  $x-&gt;bmodpow($y, $mod);  # modular exponentiation (($x ** $y) % $mod)
  $x-&gt;btdiv($y);          # division (truncated), set $x to quotient
  $x-&gt;btmod($y);          # modulus (truncated)
  $x-&gt;binv()              # inverse (1/$x)
  $x-&gt;bpow($y);           # power of arguments (x ** y)
  $x-&gt;blog();             # logarithm of $x to base e (Euler's number)
  $x-&gt;blog($base);        # logarithm of $x to base $base (e.g., base 2)
  $x-&gt;bexp();             # calculate e ** $x where e is Euler's number
  $x-&gt;bilog2();           # log2($x) rounded down to nearest int
  $x-&gt;bilog10();          # log10($x) rounded down to nearest int
  $x-&gt;bclog2();           # log2($x) rounded up to nearest int
  $x-&gt;bclog10();          # log10($x) rounded up to nearest int
  $x-&gt;bnok($y);           # combinations (binomial coefficient n over k)
  $x-&gt;bperm($y);          # permutations
  $x-&gt;bsin();             # sine
  $x-&gt;bcos();             # cosine
  $x-&gt;batan();            # inverse tangent
  $x-&gt;batan2($y);         # two-argument inverse tangent
  $x-&gt;bsqrt();            # calculate square root
  $x-&gt;broot($y);          # $y'th root of $x (e.g. $y == 3 =&gt; cubic root)
  $x-&gt;bfac();             # factorial of $x (1*2*3*4*..$x)
  $x-&gt;bdfac();            # double factorial of $x ($x*($x-2)*($x-4)*...)
  $x-&gt;btfac();            # triple factorial of $x ($x*($x-3)*($x-6)*...)
  $x-&gt;bmfac($k);          # $k'th multi-factorial of $x ($x*($x-$k)*...)
  $x-&gt;bfib($k);           # $k'th Fibonacci number
  $x-&gt;blucas($k);         # $k'th Lucas number
  $x-&gt;blsft($n);          # left shift $n places in base 2
  $x-&gt;blsft($n, $b);      # left shift $n places in base $b
  $x-&gt;brsft($n);          # right shift $n places in base 2
  $x-&gt;brsft($n, $b);      # right shift $n places in base $b
  # Bitwise methods (these modify the invocand)
  $x-&gt;bblsft($y);         # bitwise left shift
  $x-&gt;bbrsft($y);         # bitwise right shift
  $x-&gt;band($y);           # bitwise and
  $x-&gt;bior($y);           # bitwise inclusive or
  $x-&gt;bxor($y);           # bitwise exclusive or
  $x-&gt;bnot();             # bitwise not (two's complement)
  # Rounding methods (these modify the invocand)
  $x-&gt;round($A, $P, $R);  # round to accuracy or precision using
                          #   rounding mode $R
  $x-&gt;bround($n);         # accuracy: preserve $n digits
  $x-&gt;bfround($n);        # $n &gt; 0: round to $nth digit left of dec. point
                          # $n &lt; 0: round to $nth digit right of dec. point
  $x-&gt;bfloor();           # round towards minus infinity
  $x-&gt;bceil();            # round towards plus infinity
  $x-&gt;bint();             # round towards zero
  # Other mathematical methods (these don't modify the invocand)
  $x-&gt;bgcd($y);           # greatest common divisor
  $x-&gt;blcm($y);           # least common multiple
  # Object property methods (these don't modify the invocand)
  $x-&gt;sign();             # the sign, either +, - or NaN
  $x-&gt;digit($n);          # the nth digit, counting from the right
  $x-&gt;digit(-$n);         # the nth digit, counting from the left
  $x-&gt;length();           # return number of digits in number
  $x-&gt;mantissa();         # return (signed) mantissa as BigInt
  $x-&gt;exponent();         # return exponent as BigInt
  $x-&gt;parts();            # return (mantissa,exponent) as BigInt
  $x-&gt;sparts();           # mantissa and exponent (as integers)
  $x-&gt;nparts();           # mantissa and exponent (normalised)
  $x-&gt;eparts();           # mantissa and exponent (engineering notation)
  $x-&gt;dparts();           # integer and fraction part
  $x-&gt;fparts();           # numerator and denominator
  $x-&gt;numerator();        # numerator
  $x-&gt;denominator();      # denominator
  # Conversion methods (these don't modify the invocand)
  $x-&gt;bstr();             # decimal notation (possibly zero padded)
  $x-&gt;bsstr();            # string in scientific notation with integers
  $x-&gt;bnstr();            # string in normalized notation
  $x-&gt;bestr();            # string in engineering notation
  $x-&gt;bdstr();            # string in decimal notation (no padding)
  $x-&gt;bfstr();            # string in fractional notation
  $x-&gt;to_hex();           # as signed hexadecimal string
  $x-&gt;to_bin();           # as signed binary string
  $x-&gt;to_oct();           # as signed octal string
  $x-&gt;to_bytes();         # as byte string
  $x-&gt;to_ieee754($fmt);   # to bytes encoded according to IEEE 754-2008
  $x-&gt;as_hex();           # as signed hexadecimal string with "0x" prefix
  $x-&gt;as_bin();           # as signed binary string with "0b" prefix
  $x-&gt;as_oct();           # as signed octal string with "0" prefix
  # Other conversion methods (these don't modify the invocand)
  $x-&gt;numify();           # return as scalar (might overflow or underflow)</code></pre><h2>DESCRIPTION</h2>
<p>Math::BigFloat provides support for arbitrary precision floating point. Overloading is also provided for Perl operators.</p>
<p>All operators (including basic math operations) are overloaded if you declare your big floating point numbers as</p>

<pre>  $x = Math::BigFloat -&gt; new('12_3.456_789_123_456_789E-2');
</pre>
<p>Operations with overloaded operators preserve the arguments, which is exactly what you expect.</p> <h3>Input</h3>
<p>Input values to these routines may be any scalar number or string that looks like a number. Anything that is accepted by Perl as a literal numeric constant should be accepted by this module.</p>
<ul> <li>Leading and trailing whitespace is ignored.</li> <li>Leading zeros are ignored, except for floating point numbers with a binary exponent, in which case the number is interpreted as an octal floating point number. For example, &quot;01.4p+0&quot; gives 1.5, &quot;00.4p+0&quot; gives 0.5, but &quot;0.4p+0&quot; gives a NaN. And while &quot;0377&quot; gives 255, &quot;0377p0&quot; gives 255.</li> <li>If the string has a &quot;0x&quot; or &quot;0X&quot; prefix, it is interpreted as a hexadecimal number.</li> <li>If the string has a &quot;0o&quot; or &quot;0O&quot; prefix, it is interpreted as an octal number. A floating point literal with a &quot;0&quot; prefix is also interpreted as an octal number.</li> <li>If the string has a &quot;0b&quot; or &quot;0B&quot; prefix, it is interpreted as a binary number.</li> <li>Underline characters are allowed in the same way as they are allowed in literal numerical constants.</li> <li>If the string can not be interpreted, NaN is returned.</li> <li>For hexadecimal, octal, and binary floating point numbers, the exponent must be separated from the significand (mantissa) by the letter &quot;p&quot; or &quot;P&quot;, not &quot;e&quot; or &quot;E&quot; as with decimal numbers.</li>
</ul>
<p>Some examples of valid string input</p>

<pre>    Input string                Resulting value
    123                         123
    1.23e2                      123
    12300e-2                    123
    67_538_754                  67538754
    -4_5_6.7_8_9e+0_1_0         -4567890000000
    0x13a                       314
    0x13ap0                     314
    0x1.3ap+8                   314
    0x0.00013ap+24              314
    0x13a000p-12                314
    0o472                       314
    0o1.164p+8                  314
    0o0.0001164p+20             314
    0o1164000p-10               314
    0472                        472     Note!
    01.164p+8                   314
    00.0001164p+20              314
    01164000p-10                314
    0b100111010                 314
    0b1.0011101p+8              314
    0b0.00010011101p+12         314
    0b100111010000p-3           314
    0x1.921fb5p+1               3.14159262180328369140625e+0
    0o1.2677025p1               2.71828174591064453125
    01.2677025p1                2.71828174591064453125
    0b1.1001p-4                 9.765625e-2
</pre> <h3>Output</h3>
<p>Output values are usually Math::BigFloat objects.</p>
<p>Boolean operators <b>is_zero()</b>, <b>is_one()</b>, <b>is_inf()</b>, etc. return true or false.</p>
<p>Comparison operators <b>bcmp()</b> and <b>bacmp()</b>) return -1, 0, 1, or undef.</p> <h2>METHODS</h2>
<p>Math::BigFloat supports all methods that Math::BigInt supports, except it calculates non-integer results when possible. Please see Math::BigInt for a full description of each method. Below are just the most important differences:</p> <h3>Configuration methods</h3>
<dl> 
<dt><b>accuracy()</b></dt> 
<dd> <pre>    $x-&gt;accuracy(5);           # local for $x
    CLASS-&gt;accuracy(5);        # global for all members of CLASS
                               # Note: This also applies to new()!
    $A = $x-&gt;accuracy();       # read out accuracy that affects $x
    $A = CLASS-&gt;accuracy();    # read out global accuracy
    </pre> <p>Set or get the global or local accuracy, aka how many significant digits the results have. If you set a global accuracy, then this also applies to <b>new()</b>!</p> <p>Warning! The accuracy <i>sticks</i>, e.g. once you created a number under the influence of &quot;CLASS-&gt;accuracy($A)&quot;, all results from math operations with that number will also be rounded.</p> <p>In most cases, you should probably round the results explicitly using one of &quot;<b>round()</b>&quot; in Math::BigInt, &quot;<b>bround()</b>&quot; in Math::BigInt or &quot;<b>bfround()</b>&quot; in Math::BigInt or by passing the desired accuracy to the math operation as additional parameter:</p>  <pre>    my $x = Math::BigInt-&gt;new(30000);
    my $y = Math::BigInt-&gt;new(7);
    print scalar $x-&gt;copy()-&gt;bdiv($y, 2);           # print 4300
    print scalar $x-&gt;copy()-&gt;bdiv($y)-&gt;bround(2);   # print 4300
    </pre> </dd> 
<dt><b>precision()</b></dt> 
<dd> <pre>    $x-&gt;precision(-2);        # local for $x, round at the second
                              # digit right of the dot
    $x-&gt;precision(2);         # ditto, round at the second digit
                              # left of the dot
    CLASS-&gt;precision(5);      # Global for all members of CLASS
                              # This also applies to new()!
    CLASS-&gt;precision(-5);     # ditto
    $P = CLASS-&gt;precision();  # read out global precision
    $P = $x-&gt;precision();     # read out precision that affects $x
    </pre> <p>Note: You probably want to use &quot;<b>accuracy()</b>&quot; instead. With &quot;<b>accuracy()</b>&quot; you set the number of digits each result should have, with &quot;<b>precision()</b>&quot; you set the place where to round!</p> </dd>
</dl> <h3>Constructor methods</h3>
<dl> 
<dt><b>from_dec()</b></dt> 
<dd> <pre>    $x -&gt; from_hex(&quot;314159&quot;);
    $x = Math::BigInt -&gt; from_hex(&quot;314159&quot;);
    </pre> <p>Interpret input as a decimal. It is equivalent to <b>new()</b>, but does not accept anything but strings representing finite, decimal numbers.</p> </dd> 
<dt><b>from_hex()</b></dt> 
<dd> <pre>    $x -&gt; from_hex(&quot;0x1.921fb54442d18p+1&quot;);
    $x = Math::BigFloat -&gt; from_hex(&quot;0x1.921fb54442d18p+1&quot;);
    </pre> <p>Interpret input as a hexadecimal string.A prefix (&quot;0x&quot;, &quot;x&quot;, ignoring case) is optional. A single underscore character (&quot;_&quot;) may be placed between any two digits. If the input is invalid, a NaN is returned. The exponent is in base 2 using decimal digits.</p> <p>If called as an instance method, the value is assigned to the invocand.</p> </dd> 
<dt><b>from_oct()</b></dt> 
<dd> <pre>    $x -&gt; from_oct(&quot;1.3267p-4&quot;);
    $x = Math::BigFloat -&gt; from_oct(&quot;1.3267p-4&quot;);
    </pre> <p>Interpret input as an octal string. A single underscore character (&quot;_&quot;) may be placed between any two digits. If the input is invalid, a NaN is returned. The exponent is in base 2 using decimal digits.</p> <p>If called as an instance method, the value is assigned to the invocand.</p> </dd> 
<dt><b>from_bin()</b></dt> 
<dd> <pre>    $x -&gt; from_bin(&quot;0b1.1001p-4&quot;);
    $x = Math::BigFloat -&gt; from_bin(&quot;0b1.1001p-4&quot;);
    </pre> <p>Interpret input as a hexadecimal string. A prefix (&quot;0b&quot; or &quot;b&quot;, ignoring case) is optional. A single underscore character (&quot;_&quot;) may be placed between any two digits. If the input is invalid, a NaN is returned. The exponent is in base 2 using decimal digits.</p> <p>If called as an instance method, the value is assigned to the invocand.</p> </dd> 
<dt><b>from_bytes()</b></dt> 
<dd> <pre>    $x = Math::BigFloat-&gt;from_bytes(&quot;\xf3\x6b&quot;);  # $x = 62315
    </pre> <p>Interpret the input as a byte string, assuming big endian byte order. The output is always a non-negative, finite integer.</p> <p>See &quot;<b>from_bytes()</b>&quot; in Math::BigInt.</p> </dd> 
<dt><b>from_ieee754()</b></dt> 
<dd>Interpret the input as a value encoded as described in IEEE754-2008. The input can be given as a byte string, hex string, or binary string. The input is assumed to be in big-endian byte-order.  <pre>    # Both $dbl, $xr, $xh, and $xb below are 3.141592...
    $dbl = unpack &quot;d&gt;&quot;, &quot;\x40\x09\x21\xfb\x54\x44\x2d\x18&quot;;
    $raw = &quot;\x40\x09\x21\xfb\x54\x44\x2d\x18&quot;;          # raw bytes
    $xr  = Math::BigFloat -&gt; from_ieee754($raw, &quot;binary64&quot;);
    $hex = &quot;400921fb54442d18&quot;;
    $xh  = Math::BigFloat -&gt; from_ieee754($hex, &quot;binary64&quot;);
    $bin = &quot;0100000000001001001000011111101101010100010001000010110100011000&quot;;
    $xb  = Math::BigFloat -&gt; from_ieee754($bin, &quot;binary64&quot;);
    </pre> <p>Supported formats are all IEEE 754 binary formats: &quot;binary16&quot;, &quot;binary32&quot;, &quot;binary64&quot;, &quot;binary128&quot;, &quot;binary160&quot;, &quot;binary192&quot;, &quot;binary224&quot;, &quot;binary256&quot;, etc. where the number of bits is a multiple of 32 for all formats larger than &quot;binary128&quot;. Aliases are &quot;half&quot; (&quot;binary16&quot;), &quot;single&quot; (&quot;binary32&quot;), &quot;double&quot; (&quot;binary64&quot;), &quot;quadruple&quot; (&quot;binary128&quot;), &quot;octuple&quot; (&quot;binary256&quot;), and &quot;sexdecuple&quot; (&quot;binary512&quot;).</p> <p>See also &quot;<b>to_ieee754()</b>&quot;.</p> </dd> 
<dt><b>from_base()</b></dt> 
<dd>See &quot;<b>from_base()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bpi()</b></dt> 
<dd> <pre>    print Math::BigFloat-&gt;bpi(100), &quot;\n&quot;;
    </pre> <p>Calculate PI to N digits (including the 3 before the dot). The result is rounded according to the current rounding mode, which defaults to &quot;even&quot;.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>as_int()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_int();        # $y is a Math::BigInt
    </pre> <p>Returns $x as a Math::BigInt object regardless of upgrading and downgrading. If $x is finite, but not an integer, $x is truncated.</p> </dd> 
<dt><b>as_rat()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_rat();        # $y is a Math::BigRat
    </pre> <p>Returns $x a Math::BigRat object regardless of upgrading and downgrading. The invocand is not modified.</p> </dd> 
<dt><b>as_float()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_float();      # $y is a Math::BigFloat
    </pre> <p>Returns $x a Math::BigFloat object regardless of upgrading and downgrading. The invocand is not modified.</p> </dd>
</dl> <h3>Arithmetic methods</h3>
<dl> 
<dt><b>bdiv()</b></dt> 
<dd> <pre>    $x-&gt;bdiv($y);               # set $x to quotient
    ($q, $r) = $x-&gt;bdiv($y);    # also remainder
    </pre> <p>This is an alias for &quot;<b>bfdiv()</b>&quot;.</p> </dd> 
<dt><b>bmod()</b></dt> 
<dd> <pre>    $x-&gt;bmod($y);
    </pre> <p>Returns $x modulo $y. When $x is finite, and $y is finite and non-zero, the result is identical to the remainder after floored division (F-division). If, in addition, both $x and $y are integers, the result is identical to the result from Perl's % operator.</p> </dd> 
<dt><b>bfdiv()</b></dt> 
<dd> <pre>    $q = $x-&gt;bfdiv($y);
    ($q, $r) = $x-&gt;bfdiv($y);
    </pre> <p>In scalar context, divides $x by $y and returns the result to the given accuracy or precision or the default accuracy. In list context, does floored division (F-division), returning an integer $q and a remainder $r</p>  <pre>    $q = floor($x / $y)
    $r = $x - $q * $y
    </pre> <p>so that the following relationship always holds</p>  <pre>    $x = $q * $y + $r
    </pre> <p>The remainer (modulo) is equal to what is returned by &quot;$x-&gt;bmod($y)&quot;.</p> </dd> 
<dt><b>binv()</b></dt> 
<dd> <pre>    $x-&gt;binv();
    </pre> <p>Invert the value of $x, i.e., compute 1/$x.</p> </dd> 
<dt><b>bmuladd()</b></dt> 
<dd> <pre>    $x-&gt;bmuladd($y,$z);
    </pre> <p>Multiply $x by $y, and then add $z to the result.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>bexp()</b></dt> 
<dd> <pre>    $x-&gt;bexp($accuracy);            # calculate e ** X
    </pre> <p>Calculates the expression &quot;e ** $x&quot; where &quot;e&quot; is Euler's number.</p> <p>This method was added in v1.82 of Math::BigInt (April 2007).</p> </dd> 
<dt><b>bnok()</b></dt> 
<dd>See &quot;<b>bnok()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bperm()</b></dt> 
<dd>See &quot;<b>bperm()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bsin()</b></dt> 
<dd> <pre>    my $x = Math::BigFloat-&gt;new(1);
    print $x-&gt;bsin(100), &quot;\n&quot;;
    </pre> <p>Calculate the sinus of $x, modifying $x in place.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>bcos()</b></dt> 
<dd> <pre>    my $x = Math::BigFloat-&gt;new(1);
    print $x-&gt;bcos(100), &quot;\n&quot;;
    </pre> <p>Calculate the cosinus of $x, modifying $x in place.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>batan()</b></dt> 
<dd> <pre>    my $x = Math::BigFloat-&gt;new(1);
    print $x-&gt;batan(100), &quot;\n&quot;;
    </pre> <p>Calculate the arcus tanges of $x, modifying $x in place. See also &quot;<b>batan2()</b>&quot;.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>batan2()</b></dt> 
<dd> <pre>    my $y = Math::BigFloat-&gt;new(2);
    my $x = Math::BigFloat-&gt;new(3);
    print $y-&gt;batan2($x), &quot;\n&quot;;
    </pre> <p>Calculate the arcus tanges of $y divided by $x, modifying $y in place. See also &quot;<b>batan()</b>&quot;.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>bgcd()</b></dt> 
<dd> <pre>    $x -&gt; bgcd($y);             # GCD of $x and $y
    $x -&gt; bgcd($y, $z, ...);    # GCD of $x, $y, $z, ...
    </pre> <p>Returns the greatest common divisor (GCD), which is the number with the largest absolute value such that $x/$gcd, $y/$gcd, ... is an integer. For example, when the operands are 0.8 and 1.2, the GCD is 0.4. This is a generalisation of the ordinary GCD for integers. See &quot;<b>gcd()</b>&quot; in Math::BigInt.</p> </dd>
</dl> <h3>String conversion methods</h3>
<dl> 
<dt><b>bstr()</b></dt> 
<dd> <pre>    my $x = Math::BigRat-&gt;new('8/4');
    print $x-&gt;bstr(), &quot;\n&quot;;             # prints 1/2
    </pre> <p>Returns a string representing the number.</p> </dd> 
<dt><b>bsstr()</b></dt> 
<dd>See &quot;<b>bsstr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bnstr()</b></dt> 
<dd>See &quot;<b>bnstr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bestr()</b></dt> 
<dd>See &quot;<b>bestr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bdstr()</b></dt> 
<dd>See &quot;<b>bdstr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>to_bytes()</b></dt> 
<dd>See &quot;<b>to_bytes()</b>&quot; in Math::BigInt.</dd> 
<dt><b>to_ieee754()</b></dt> 
<dd>Encodes the invocand as a byte string in the given format as specified in IEEE 754-2008. Note that the encoded value is the nearest possible representation of the value. This value might not be exactly the same as the value in the invocand.  <pre>    # $x = 3.1415926535897932385
    $x = Math::BigFloat -&gt; bpi(30);
    $b = $x -&gt; to_ieee754(&quot;binary64&quot;);  # encode as 8 bytes
    $h = unpack &quot;H*&quot;, $b;               # &quot;400921fb54442d18&quot;
    # 3.141592653589793115997963...
    $y = Math::BigFloat -&gt; from_ieee754($h, &quot;binary64&quot;);
    </pre> <p>All binary formats in IEEE 754-2008 are accepted. For convenience, som aliases are recognized: &quot;half&quot; for &quot;binary16&quot;, &quot;single&quot; for &quot;binary32&quot;, &quot;double&quot; for &quot;binary64&quot;, &quot;quadruple&quot; for &quot;binary128&quot;, &quot;octuple&quot; for &quot;binary256&quot;, and &quot;sexdecuple&quot; for &quot;binary512&quot;.</p> <p>See also &quot;<b>from_ieee754()</b>&quot;, &lt;https://en.wikipedia.org/wiki/IEEE_754&gt;.</p> </dd>
</dl> <h3>ACCURACY AND PRECISION</h3>
<p>See also: Rounding.</p>
<p>Math::BigFloat supports both precision (rounding to a certain place before or after the dot) and accuracy (rounding to a certain number of digits). For a full documentation, examples and tips on these topics please see the large section about rounding in Math::BigInt.</p>
<p>Since things like sqrt(2) or &quot;1 / 3&quot; must presented with a limited accuracy lest a operation consumes all resources, each operation produces no more than the requested number of digits.</p>
<p>If there is no global precision or accuracy set, <b>and</b> the operation in question was not called with a requested precision or accuracy, <b>and</b> the input $x has no accuracy or precision set, then a fallback parameter will be used. For historical reasons, it is called &quot;div_scale&quot; and can be accessed via:</p>

<pre>    $d = Math::BigFloat-&gt;div_scale();       # query
    Math::BigFloat-&gt;div_scale($n);          # set to $n digits
</pre>
<p>The default value for &quot;div_scale&quot; is 40.</p>
<p>In case the result of one operation has more digits than specified, it is rounded. The rounding mode taken is either the default mode, or the one supplied to the operation after the <i>scale</i>:</p>

<pre>    $x = Math::BigFloat-&gt;new(2);
    Math::BigFloat-&gt;accuracy(5);              # 5 digits max
    $y = $x-&gt;copy()-&gt;bdiv(3);                 # gives 0.66667
    $y = $x-&gt;copy()-&gt;bdiv(3,6);               # gives 0.666667
    $y = $x-&gt;copy()-&gt;bdiv(3,6,undef,'odd');   # gives 0.666667
    Math::BigFloat-&gt;round_mode('zero');
    $y = $x-&gt;copy()-&gt;bdiv(3,6);               # will also give 0.666667
</pre>
<p>Note that &quot;Math::BigFloat-&gt;accuracy()&quot; and &quot;Math::BigFloat-&gt;precision()&quot; set the global variables, and thus <b>any</b> newly created number will be subject to the global rounding <b>immediately</b>. This means that in the examples above, the 3 as argument to &quot;<b>bdiv()</b>&quot; will also get an accuracy of <b>5</b>.</p>
<p>It is less confusing to either calculate the result fully, and afterwards round it explicitly, or use the additional parameters to the math functions like so:</p>

<pre>    use Math::BigFloat;
    $x = Math::BigFloat-&gt;new(2);
    $y = $x-&gt;copy()-&gt;bdiv(3);
    print $y-&gt;bround(5),&quot;\n&quot;;               # gives 0.66667
    or
    use Math::BigFloat;
    $x = Math::BigFloat-&gt;new(2);
    $y = $x-&gt;copy()-&gt;bdiv(3,5);             # gives 0.66667
    print &quot;$y\n&quot;;
</pre> <h3>Rounding</h3>
<dl> 
<dt>bfround ( +$scale )</dt> 
<dd>Rounds to the $scale'th place left from the '.', counting from the dot. The first digit is numbered 1.</dd> 
<dt>bfround ( -$scale )</dt> 
<dd>Rounds to the $scale'th place right from the '.', counting from the dot.</dd> 
<dt>bfround ( 0 )</dt> 
<dd>Rounds to an integer.</dd> 
<dt>bround ( +$scale )</dt> 
<dd>Preserves accuracy to $scale digits from the left (aka significant digits) and pads the rest with zeros. If the number is between 1 and -1, the significant digits count from the first non-zero after the '.'</dd> 
<dt>bround ( -$scale ) and bround ( 0 )</dt> 
<dd>These are effectively no-ops.</dd>
</dl>
<p>All rounding functions take as a second parameter a rounding mode from one of the following: 'even', 'odd', '+inf', '-inf', 'zero', 'trunc' or 'common'.</p>
<p>The default rounding mode is 'even'. By using &quot;Math::BigFloat-&gt;round_mode($round_mode);&quot; you can get and set the default mode for subsequent rounding. The usage of &quot;$Math::BigFloat::$round_mode&quot; is no longer supported. The second parameter to the round functions then overrides the default temporarily.</p>
<p>The &quot;<b>as_int()</b>&quot; method returns a BigInt from a Math::BigFloat. It uses 'trunc' as rounding mode to make it equivalent to:</p>

<pre>    $x = 2.5;
    $y = int($x) + 2;
</pre>
<p>You can override this by passing the desired rounding mode as parameter to &quot;<b>as_int()</b>&quot;:</p>

<pre>    $x = Math::BigFloat-&gt;new(2.5);
    $y = $x-&gt;as_number('odd');      # $y = 3
</pre> <h2>NUMERIC LITERALS</h2>
<p>After &quot;use Math::BigFloat ':constant'&quot; all numeric literals in the given scope are converted to &quot;Math::BigFloat&quot; objects. This conversion happens at compile time.</p>
<p>For example,</p>

<pre>    perl -MMath::BigFloat=:constant -le 'print 2e-150'
</pre>
<p>prints the exact value of 2e-150. Note that without conversion of constants the expression 2e-150 is calculated using Perl scalars, which leads to an inaccuracte result.</p>
<p>Note that strings are not affected, so that</p>

<pre>    use Math::BigFloat qw/:constant/;
    $y = &quot;1234567890123456789012345678901234567890&quot;
            + &quot;123456789123456789&quot;;
</pre>
<p>does not give you what you expect. You need an explicit Math::BigFloat-&gt;<b>new()</b> around at least one of the operands. You should also quote large constants to prevent loss of precision:</p>

<pre>    use Math::BigFloat;
    $x = Math::BigFloat-&gt;new(&quot;1234567889123456789123456789123456789&quot;);
</pre>
<p>Without the quotes Perl converts the large number to a floating point constant at compile time, and then converts the result to a Math::BigFloat object at runtime, which results in an inaccurate result.</p> <h3>Hexadecimal, octal, and binary floating point literals</h3>
<p>Perl (and this module) accepts hexadecimal, octal, and binary floating point literals, but use them with care with Perl versions before v5.32.0, because some versions of Perl silently give the wrong result. Below are some examples of different ways to write the number decimal 314.</p>
<p>Hexadecimal floating point literals:</p>

<pre>    0x1.3ap+8         0X1.3AP+8
    0x1.3ap8          0X1.3AP8
    0x13a0p-4         0X13A0P-4
</pre>
<p>Octal floating point literals (with &quot;0&quot; prefix):</p>

<pre>    01.164p+8         01.164P+8
    01.164p8          01.164P8
    011640p-4         011640P-4
</pre>
<p>Octal floating point literals (with &quot;0o&quot; prefix) (requires v5.34.0):</p>

<pre>    0o1.164p+8        0O1.164P+8
    0o1.164p8         0O1.164P8
    0o11640p-4        0O11640P-4
</pre>
<p>Binary floating point literals:</p>

<pre>    0b1.0011101p+8    0B1.0011101P+8
    0b1.0011101p8     0B1.0011101P8
    0b10011101000p-2  0B10011101000P-2
</pre> <h3>Math library</h3>
<p>Math with the numbers is done (by default) by a module called Math::BigInt::Calc. This is equivalent to saying:</p>

<pre>    use Math::BigFloat lib =&gt; &quot;Calc&quot;;
</pre>
<p>You can change this by using:</p>

<pre>    use Math::BigFloat lib =&gt; &quot;GMP&quot;;
</pre>
<p><b>Note</b>: General purpose packages should not be explicit about the library to use; let the script author decide which is best.</p>
<p>Note: The keyword 'lib' will warn when the requested library could not be loaded. To suppress the warning use 'try' instead:</p>

<pre>    use Math::BigFloat try =&gt; &quot;GMP&quot;;
</pre>
<p>If your script works with huge numbers and Calc is too slow for them, you can also for the loading of one of these libraries and if none of them can be used, the code will die:</p>

<pre>    use Math::BigFloat only =&gt; &quot;GMP,Pari&quot;;
</pre>
<p>The following would first try to find Math::BigInt::Foo, then Math::BigInt::Bar, and when this also fails, revert to Math::BigInt::Calc:</p>

<pre>    use Math::BigFloat lib =&gt; &quot;Foo,Math::BigInt::Bar&quot;;
</pre>
<p>See the respective low-level library documentation for further details.</p>
<p>See Math::BigInt for more details about using a different low-level library.</p> <h2>EXPORTS</h2>
<p>&quot;Math::BigFloat&quot; exports nothing by default, but can export the &quot;<b>bpi()</b>&quot; method:</p>

<pre>    use Math::BigFloat qw/bpi/;
    print bpi(10), &quot;\n&quot;;
</pre>
<dl> 
<dt>Modifying and =</dt> 
<dd>Beware of:  <pre>    $x = Math::BigFloat-&gt;new(5);
    $y = $x;
    </pre> <p>It will not do what you think, e.g. making a copy of $x. Instead it just makes a second reference to the <b>same</b> object and stores it in $y. Thus anything that modifies $x will modify $y (except overloaded math operators), and vice versa. See Math::BigInt for details and how to avoid that.</p> </dd> 
<dt><b>precision()</b> vs. <b>accuracy()</b></dt> 
<dd>A common pitfall is to use &quot;<b>precision()</b>&quot; when you want to round a result to a certain number of digits:  <pre>    use Math::BigFloat;
    Math::BigFloat-&gt;precision(4);           # does not do what you
                                            # think it does
    my $x = Math::BigFloat-&gt;new(12345);     # rounds $x to &quot;12000&quot;!
    print &quot;$x\n&quot;;                           # print &quot;12000&quot;
    my $y = Math::BigFloat-&gt;new(3);         # rounds $y to &quot;0&quot;!
    print &quot;$y\n&quot;;                           # print &quot;0&quot;
    $z = $x / $y;                           # 12000 / 0 =&gt; NaN!
    print &quot;$z\n&quot;;
    print $z-&gt;precision(),&quot;\n&quot;;             # 4
    </pre> <p>Replacing &quot;<b>precision()</b>&quot; with &quot;<b>accuracy()</b>&quot; is probably not what you want, either:</p>  <pre>    use Math::BigFloat;
    Math::BigFloat-&gt;accuracy(4);          # enables global rounding:
    my $x = Math::BigFloat-&gt;new(123456);  # rounded immediately
                                          #   to &quot;12350&quot;
    print &quot;$x\n&quot;;                         # print &quot;123500&quot;
    my $y = Math::BigFloat-&gt;new(3);       # rounded to &quot;3
    print &quot;$y\n&quot;;                         # print &quot;3&quot;
    print $z = $x-&gt;copy()-&gt;bdiv($y),&quot;\n&quot;; # 41170
    print $z-&gt;accuracy(),&quot;\n&quot;;            # 4
    </pre> <p>What you want to use instead is:</p>  <pre>    use Math::BigFloat;
    my $x = Math::BigFloat-&gt;new(123456);    # no rounding
    print &quot;$x\n&quot;;                           # print &quot;123456&quot;
    my $y = Math::BigFloat-&gt;new(3);         # no rounding
    print &quot;$y\n&quot;;                           # print &quot;3&quot;
    print $z = $x-&gt;copy()-&gt;bdiv($y,4),&quot;\n&quot;; # 41150
    print $z-&gt;accuracy(),&quot;\n&quot;;              # undef
    </pre> <p>In addition to computing what you expected, the last example also does <b>not</b> &quot;taint&quot; the result with an accuracy or precision setting, which would influence any further operation.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-math-bigint at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=Math-BigInt&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Math::BigFloat
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;https://github.com/pjacklam/p5-Math-BigInt&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=Math-BigInt&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Math-BigInt&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=Math-BigInt&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Math::BigInt and Math::BigRat as well as the backend libraries Math::BigInt::FastCalc, Math::BigInt::GMP, and Math::BigInt::Pari, Math::BigInt::GMPz, and Math::BigInt::BitVect.</p>
<p>The pragmas bigint, bigfloat, and bigrat might also be of interest. In addition there is the bignum pragma which does upgrading and downgrading.</p> <h2>AUTHORS</h2>
<ul> <li>Mark Biggar, overloaded interface by Ilya Zakharevich, 1996-2001.</li> <li>Completely rewritten by Tels &lt;http://bloodgate.com&gt; in 2001-2008.</li> <li>Florian Ragwitz &lt;flora@cpan.org&gt;, 2010.</li> <li>Peter John Acklam &lt;pjacklam@gmail.com&gt;, 2011-.</li>
</ul>
