---
title: "Math::BigRat(3)"
name: "math-bigrat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigrat/"
description: "Math::BigRat – arbitrary size rational number math package"
---

<p>Math::BigRat – arbitrary size rational number math package</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::BigRat;
  # Generic constructor method (always returns a new object)
  $x = Math::BigRat-&gt;new($str);             # defaults to 0
  $x = Math::BigRat-&gt;new('256');            # from decimal
  $x = Math::BigRat-&gt;new('0256');           # from decimal
  $x = Math::BigRat-&gt;new('0xcafe');         # from hexadecimal
  $x = Math::BigRat-&gt;new('0x1.fap+7');      # from hexadecimal
  $x = Math::BigRat-&gt;new('0o377');          # from octal
  $x = Math::BigRat-&gt;new('0o1.35p+6');      # from octal
  $x = Math::BigRat-&gt;new('0b101');          # from binary
  $x = Math::BigRat-&gt;new('0b1.101p+3');     # from binary
  # Specific constructor methods (no prefix needed; when used as
  # instance method, the value is assigned to the invocand)
  $x = Math::BigRat-&gt;from_dec('234');       # from decimal
  $x = Math::BigRat-&gt;from_hex('cafe');      # from hexadecimal
  $x = Math::BigRat-&gt;from_hex('1.fap+7');   # from hexadecimal
  $x = Math::BigRat-&gt;from_oct('377');       # from octal
  $x = Math::BigRat-&gt;from_oct('1.35p+6');   # from octal
  $x = Math::BigRat-&gt;from_bin('1101');      # from binary
  $x = Math::BigRat-&gt;from_bin('1.101p+3');  # from binary
  $x = Math::BigRat-&gt;from_bytes($bytes);    # from byte string
  $x = Math::BigRat-&gt;from_base('why', 36);  # from any base
  $x = Math::BigRat-&gt;from_base_num([1, 0], 2);  # from any base
  $x = Math::BigRat-&gt;from_ieee754($b, $fmt);    # from IEEE-754 bytes
  $x = Math::BigRat-&gt;bzero();               # create a +0
  $x = Math::BigRat-&gt;bone();                # create a +1
  $x = Math::BigRat-&gt;bone('-');             # create a -1
  $x = Math::BigRat-&gt;binf();                # create a +inf
  $x = Math::BigRat-&gt;binf('-');             # create a -inf
  $x = Math::BigRat-&gt;bnan();                # create a Not-A-Number
  $x = Math::BigRat-&gt;bpi();                 # returns pi
  $y = $x-&gt;copy();        # make a copy (unlike $y = $x)
  $y = $x-&gt;as_int();      # return as a Math::BigInt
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
  $x-&gt;bdigitsum();        # sum of decimal digits
  $x-&gt;binc();             # increment $x by 1
  $x-&gt;bdec();             # decrement $x by 1
  $x-&gt;badd($y);           # addition (add $y to $x)
  $x-&gt;bsub($y);           # subtraction (subtract $y from $x)
  $x-&gt;bmul($y);           # multiplication (multiply $x by $y)
  $x-&gt;bmuladd($y, $z);    # $x = $x * $y + $z
  $x-&gt;bdiv($y);           # division (floored)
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
  $x-&gt;buparrow($n, $y);   # Knuth's up-arrow notation
  $x-&gt;bhyperop($n, $y);   # n'th hyperoprator
  $x-&gt;backermann($y);     # the Ackermann function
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
  $x-&gt;digitsum();         # sum of decimal digits
  $x-&gt;length();           # return number of digits in number
  $x-&gt;mantissa();         # return (signed) mantissa as a Math::BigInt
  $x-&gt;exponent();         # return exponent as a Math::BigInt
  $x-&gt;parts();            # return (mantissa,exponent) as a Math::BigInt
  $x-&gt;sparts();           # mantissa and exponent (as integers)
  $x-&gt;nparts();           # mantissa and exponent (normalised)
  $x-&gt;eparts();           # mantissa and exponent (engineering notation)
  $x-&gt;dparts();           # integer and fraction part
  $x-&gt;fparts();           # numerator and denominator
  $x-&gt;numerator();        # numerator
  $x-&gt;denominator();      # denominator
  # Conversion methods (these don't modify the invocand)
  $x-&gt;bstr();             # decimal notation (possibly zero padded)
  $x-&gt;bnstr();            # string in normalized notation
  $x-&gt;bestr();            # string in engineering notation
  $x-&gt;bdstr();            # string in decimal notation (no padding)
  $x-&gt;bfstr();            # string in fractional notation
  $x-&gt;to_hex();           # as signed hexadecimal string
  $x-&gt;to_bin();           # as signed binary string
  $x-&gt;to_oct();           # as signed octal string
  $x-&gt;to_bytes();         # as byte string
  $x-&gt;to_base($b);        # as string in any base
  $x-&gt;to_base_num($b);    # as array of integers in any base
  $x-&gt;to_ieee754($fmt);   # to bytes encoded according to IEEE 754-2008
  $x-&gt;as_hex();           # as signed hexadecimal string with "0x" prefix
  $x-&gt;as_bin();           # as signed binary string with "0b" prefix
  $x-&gt;as_oct();           # as signed octal string with "0" prefix
  # Other conversion methods (these don't modify the invocand)
  $x-&gt;numify();           # return as scalar (might overflow or underflow)</code></pre><h2>DESCRIPTION</h2>
<p>Math::BigRat complements Math::BigInt and Math::BigFloat by providing support for arbitrary big rational numbers.</p> <h3>Math Library</h3>
<p>You can change the underlying module that does the low-level math operations by using:</p>

<pre>    use Math::BigRat try =&gt; 'GMP';
</pre>
<p>Note: This needs Math::BigInt::GMP installed.</p>
<p>The following would first try to find Math::BigInt::Foo, then Math::BigInt::Bar, and when this also fails, revert to Math::BigInt::Calc:</p>

<pre>    use Math::BigRat try =&gt; 'Foo,Math::BigInt::Bar';
</pre>
<p>If you want to get warned when the fallback occurs, replace &quot;try&quot; with &quot;lib&quot;:</p>

<pre>    use Math::BigRat lib =&gt; 'Foo,Math::BigInt::Bar';
</pre>
<p>If you want the code to die instead, replace &quot;try&quot; with &quot;only&quot;:</p>

<pre>    use Math::BigRat only =&gt; 'Foo,Math::BigInt::Bar';
</pre> <h2>METHODS</h2>
<p>Any methods not listed here are derived from Math::BigFloat (or Math::BigInt), so make sure you check these two modules for further information.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;new('1/3');
    </pre> <p>Create a new Math::BigRat object. Input can come in various forms:</p>  <pre>    $x = Math::BigRat-&gt;new(123);                            # scalars
    $x = Math::BigRat-&gt;new('inf');                          # infinity
    $x = Math::BigRat-&gt;new('123.3');                        # float
    $x = Math::BigRat-&gt;new('1/3');                          # simple string
    $x = Math::BigRat-&gt;new('1 / 3');                        # spaced
    $x = Math::BigRat-&gt;new('1 / 0.1');                      # w/ floats
    $x = Math::BigRat-&gt;new(Math::BigInt-&gt;new(3));           # BigInt
    $x = Math::BigRat-&gt;new(Math::BigFloat-&gt;new('3.1'));     # BigFloat
    $x = Math::BigRat-&gt;new(Math::BigInt::Lite-&gt;new('2'));   # BigLite
    # You can also give D and N as different objects:
    $x = Math::BigRat-&gt;new(
            Math::BigInt-&gt;new(-123),
            Math::BigInt-&gt;new(7),
         );                      # =&gt; -123/7
    </pre> </dd> 
<dt><b>from_dec()</b></dt> 
<dd> <pre>    my $h = Math::BigRat-&gt;from_dec(&quot;1.2&quot;);
    </pre> <p>Create a BigRat from a decimal number in string form. It is equivalent to &quot;<b>new()</b>&quot;, but does not accept anything but strings representing finite, decimal numbers.</p> </dd> 
<dt><b>from_hex()</b></dt> 
<dd> <pre>    my $h = Math::BigRat-&gt;from_hex(&quot;0x10&quot;);
    </pre> <p>Create a BigRat from a hexadecimal number in string form.</p> </dd> 
<dt><b>from_oct()</b></dt> 
<dd> <pre>    my $o = Math::BigRat-&gt;from_oct(&quot;020&quot;);
    </pre> <p>Create a BigRat from an octal number in string form.</p> </dd> 
<dt><b>from_bin()</b></dt> 
<dd> <pre>    my $b = Math::BigRat-&gt;from_bin(&quot;0b10000000&quot;);
    </pre> <p>Create a BigRat from an binary number in string form.</p> </dd> 
<dt><b>from_bytes()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;from_bytes(&quot;\xf3\x6b&quot;);  # $x = 62315
    </pre> <p>Interpret the input as a byte string, assuming big endian byte order. The output is always a non-negative, finite integer.</p> <p>See &quot;<b>from_bytes()</b>&quot; in Math::BigInt.</p> </dd> 
<dt><b>from_ieee754()</b></dt> 
<dd> <pre>    # set $x to 13176795/4194304, the closest value to pi that can be
    # represented in the binary32 (single) format
    $x = Math::BigRat -&gt; from_ieee754(&quot;40490fdb&quot;, &quot;binary32&quot;);
    </pre> <p>Interpret the input as a value encoded as described in IEEE754-2008.</p> <p>See &quot;<b>from_ieee754()</b>&quot; in Math::BigFloat.</p> </dd> 
<dt><b>from_base()</b></dt> 
<dd>See &quot;<b>from_base()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bzero()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;bzero();
    </pre> <p>Creates a new BigRat object representing zero. If used on an object, it will set it to zero:</p>  <pre>    $x-&gt;bzero();
    </pre> </dd> 
<dt><b>bone()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;bone($sign);
    </pre> <p>Creates a new BigRat object representing one. The optional argument is either '-' or '+', indicating whether you want one or minus one. If used on an object, it will set it to one:</p>  <pre>    $x-&gt;bone();                 # +1
    $x-&gt;bone('-');              # -1
    </pre> </dd> 
<dt><b>binf()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;binf($sign);
    </pre> <p>Creates a new BigRat object representing infinity. The optional argument is either '-' or '+', indicating whether you want infinity or minus infinity. If used on an object, it will set it to infinity:</p>  <pre>    $x-&gt;binf();
    $x-&gt;binf('-');
    </pre> </dd> 
<dt><b>bnan()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;bnan();
    </pre> <p>Creates a new BigRat object representing NaN (Not A Number). If used on an object, it will set it to NaN:</p>  <pre>    $x-&gt;bnan();
    </pre> </dd> 
<dt><b>bpi()</b></dt> 
<dd> <pre>    $x = Math::BigRat -&gt; bpi();         # default accuracy
    $x = Math::BigRat -&gt; bpi(7);        # specified accuracy
    </pre> <p>Returns a rational approximation of PI accurate to the specified accuracy or the default accuracy if no accuracy is specified. If called as an instance method, the value is assigned to the invocand.</p>  <pre>    $x = Math::BigRat -&gt; bpi(1);        # returns &quot;3&quot;
    $x = Math::BigRat -&gt; bpi(3);        # returns &quot;22/7&quot;
    $x = Math::BigRat -&gt; bpi(7);        # returns &quot;355/113&quot;
    </pre> </dd> 
<dt><b>copy()</b></dt> 
<dd> <pre>    my $z = $x-&gt;copy();
    </pre> <p>Makes a deep copy of the object.</p> <p>Please see the documentation in Math::BigInt for further details.</p> </dd> 
<dt><b>as_int()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_int();        # $y is a Math::BigInt
    </pre> <p>Returns $x as a Math::BigInt object regardless of upgrading and downgrading. If $x is finite, but not an integer, $x is truncated.</p> </dd> 
<dt><b>as_rat()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_rat();        # $y is a Math::BigRat
    </pre> <p>Returns $x a Math::BigRat object regardless of upgrading and downgrading. The invocand is not modified.</p> </dd> 
<dt><b>as_float()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;new('13/7');
    print $x-&gt;as_float(), &quot;\n&quot;;             # '1'
    $x = Math::BigRat-&gt;new('2/3');
    print $x-&gt;as_float(5), &quot;\n&quot;;            # '0.66667'
    </pre> <p>Returns a copy of the object as Math::BigFloat object regardless of upgrading and downgrading, preserving the accuracy as wanted, or the default of 40 digits.</p> </dd> 
<dt><b>bround()</b>/<b>round()</b>/<b>bfround()</b></dt> 
<dd>Are not yet implemented.</dd> 
<dt><b>is_zero()</b></dt> 
<dd> <pre>    print &quot;$x is 0\n&quot; if $x-&gt;is_zero();
    </pre> <p>Return true if $x is exactly zero, otherwise false.</p> </dd> 
<dt><b>is_one()</b></dt> 
<dd> <pre>    print &quot;$x is 1\n&quot; if $x-&gt;is_one();
    </pre> <p>Return true if $x is exactly one, otherwise false.</p> </dd> 
<dt><b>is_finite()</b></dt> 
<dd> <pre>    $x-&gt;is_finite();    # true if $x is not +inf, -inf or NaN
    </pre> <p>Returns true if the invocand is a finite number, i.e., it is neither +inf, -inf, nor NaN.</p> </dd> 
<dt><b>is_positive()</b></dt> 
 
<dt><b>is_pos()</b></dt> 
<dd> <pre>    print &quot;$x is &gt;= 0\n&quot; if $x-&gt;is_positive();
    </pre> <p>Return true if $x is positive (greater than or equal to zero), otherwise false. Please note that '+inf' is also positive, while 'NaN' and '-inf' aren't.</p> <p>&quot;<b>is_positive()</b>&quot; is an alias for &quot;<b>is_pos()</b>&quot;.</p> </dd> 
<dt><b>is_negative()</b></dt> 
 
<dt><b>is_neg()</b></dt> 
<dd> <pre>    print &quot;$x is &lt; 0\n&quot; if $x-&gt;is_negative();
    </pre> <p>Return true if $x is negative (smaller than zero), otherwise false. Please note that '-inf' is also negative, while 'NaN' and '+inf' aren't.</p> <p>&quot;<b>is_negative()</b>&quot; is an alias for &quot;<b>is_neg()</b>&quot;.</p> </dd> 
<dt><b>is_odd()</b></dt> 
<dd> <pre>    print &quot;$x is odd\n&quot; if $x-&gt;is_odd();
    </pre> <p>Return true if $x is odd, otherwise false.</p> </dd> 
<dt><b>is_even()</b></dt> 
<dd> <pre>    print &quot;$x is even\n&quot; if $x-&gt;is_even();
    </pre> <p>Return true if $x is even, otherwise false.</p> </dd> 
<dt><b>is_int()</b></dt> 
<dd> <pre>    print &quot;$x is an integer\n&quot; if $x-&gt;is_int();
    </pre> <p>Return true if $x has a denominator of 1 (e.g. no fraction parts), otherwise false. Please note that '-inf', 'inf' and 'NaN' aren't integer.</p> </dd>
</dl> <h3>Comparison methods</h3>
<p>None of these methods modify the invocand object. Note that a &quot;NaN&quot; is neither less than, greater than, or equal to anything else, even a &quot;NaN&quot;.</p>
<dl> 
<dt><b>bcmp()</b></dt> 
<dd> <pre>    $x-&gt;bcmp($y);
    </pre> <p>Compares $x with $y and takes the sign into account. Returns -1, 0, 1 or undef.</p> </dd> 
<dt><b>bacmp()</b></dt> 
<dd> <pre>    $x-&gt;bacmp($y);
    </pre> <p>Compares $x with $y while ignoring their sign. Returns -1, 0, 1 or undef.</p> </dd> 
<dt><b>beq()</b></dt> 
<dd> <pre>    $x -&gt; beq($y);
    </pre> <p>Returns true if and only if $x is equal to $y, and false otherwise.</p> </dd> 
<dt><b>bne()</b></dt> 
<dd> <pre>    $x -&gt; bne($y);
    </pre> <p>Returns true if and only if $x is not equal to $y, and false otherwise.</p> </dd> 
<dt><b>blt()</b></dt> 
<dd> <pre>    $x -&gt; blt($y);
    </pre> <p>Returns true if and only if $x is equal to $y, and false otherwise.</p> </dd> 
<dt><b>ble()</b></dt> 
<dd> <pre>    $x -&gt; ble($y);
    </pre> <p>Returns true if and only if $x is less than or equal to $y, and false otherwise.</p> </dd> 
<dt><b>bgt()</b></dt> 
<dd> <pre>    $x -&gt; bgt($y);
    </pre> <p>Returns true if and only if $x is greater than $y, and false otherwise.</p> </dd> 
<dt><b>bge()</b></dt> 
<dd> <pre>    $x -&gt; bge($y);
    </pre> <p>Returns true if and only if $x is greater than or equal to $y, and false otherwise.</p> </dd> 
<dt><b>blsft()</b>/<b>brsft()</b></dt> 
<dd>Used to shift numbers left/right. <p>Please see the documentation in Math::BigInt for further details.</p> </dd> 
<dt><b>bneg()</b></dt> 
<dd> <pre>    $x-&gt;bneg();
    </pre> <p>Used to negate the object in-place.</p> </dd> 
<dt><b>bnorm()</b></dt> 
<dd> <pre>    $x-&gt;bnorm();
    </pre> <p>Reduce the number to the shortest form. This routine is called automatically whenever it is needed.</p> </dd> 
<dt><b>binc()</b></dt> 
<dd> <pre>    $x-&gt;binc();
    </pre> <p>Increments $x by 1 and returns the result.</p> </dd> 
<dt><b>bdec()</b></dt> 
<dd> <pre>    $x-&gt;bdec();
    </pre> <p>Decrements $x by 1 and returns the result.</p> </dd> 
<dt><b>badd()</b></dt> 
<dd> <pre>    $x-&gt;badd($y);
    </pre> <p>Adds $y to $x and returns the result.</p> </dd> 
<dt><b>bsub()</b></dt> 
<dd> <pre>    $x-&gt;bsub($y);
    </pre> <p>Subtracts $y from $x and returns the result.</p> </dd> 
<dt><b>bmul()</b></dt> 
<dd> <pre>    $x-&gt;bmul($y);
    </pre> <p>Multiplies $y to $x and returns the result.</p> </dd> 
<dt><b>bdiv()</b></dt> 
<dd> <pre>    $q = $x-&gt;bdiv($y);
    ($q, $r) = $x-&gt;bdiv($y);
    </pre> <p>In scalar context, divides $x by $y and returns the result. In list context, does floored division (F-division), returning an integer $q and a remainder $r so that $x = $q * $y + $r. The remainer (modulo) is equal to what is returned by &quot;$x-&gt;bmod($y)&quot;.</p> </dd> 
<dt><b>bmod()</b></dt> 
<dd> <pre>    $x-&gt;bmod($y);
    </pre> <p>Returns $x modulo $y. When $x is finite, and $y is finite and non-zero, the result is identical to the remainder after floored division (F-division). If, in addition, both $x and $y are integers, the result is identical to the result from Perl's % operator.</p> </dd> 
<dt><b>binv()</b></dt> 
<dd> <pre>    $x-&gt;binv();
    </pre> <p>Inverse of $x.</p> </dd> 
<dt><b>bsqrt()</b></dt> 
<dd> <pre>    $x-&gt;bsqrt();
    </pre> <p>Calculate the square root of $x.</p> </dd> 
<dt><b>bpow()</b></dt> 
<dd> <pre>    $x-&gt;bpow($y);
    </pre> <p>Compute $x ** $y.</p> <p>Please see the documentation in Math::BigInt for further details.</p> </dd> 
<dt><b>broot()</b></dt> 
<dd> <pre>    $x-&gt;broot($n);
    </pre> <p>Calculate the N'th root of $x.</p> </dd> 
<dt><b>bmodpow()</b></dt> 
<dd> <pre>    $num-&gt;bmodpow($exp,$mod);           # modular exponentiation
                                        # ($num**$exp % $mod)
    </pre> <p>Returns the value of $num taken to the power $exp in the modulus $mod using binary exponentiation. &quot;bmodpow&quot; is far superior to writing</p>  <pre>    $num ** $exp % $mod
    </pre> <p>because it is much faster - it reduces internal variables into the modulus whenever possible, so it operates on smaller numbers.</p> <p>&quot;bmodpow&quot; also supports negative exponents.</p>  <pre>    bmodpow($num, -1, $mod)
    </pre> <p>is exactly equivalent to</p>  <pre>    bmodinv($num, $mod)
    </pre> </dd> 
<dt><b>bmodinv()</b></dt> 
<dd> <pre>    $x-&gt;bmodinv($mod);          # modular multiplicative inverse
    </pre> <p>Returns the multiplicative inverse of $x modulo $mod. If</p>  <pre>    $y = $x -&gt; copy() -&gt; bmodinv($mod)
    </pre> <p>then $y is the number closest to zero, and with the same sign as $mod, satisfying</p>  <pre>    ($x * $y) % $mod = 1 % $mod
    </pre> <p>If $x and $y are non-zero, they must be relative primes, i.e., &quot;bgcd($y, $mod)==1&quot;. '&quot;NaN&quot;' is returned when no modular multiplicative inverse exists.</p> </dd> 
<dt><b>blog()</b></dt> 
<dd> <pre>    $x-&gt;blog($base, $accuracy);         # logarithm of x to the base $base
    </pre> <p>If $base is not defined, Euler's number (e) is used:</p>  <pre>    print $x-&gt;blog(undef, 100);         # log(x) to 100 digits
    </pre> </dd> 
<dt><b>bexp()</b></dt> 
<dd> <pre>    $x-&gt;bexp($accuracy);        # calculate e ** X
    </pre> <p>Calculates two integers A and B so that A/B is equal to &quot;e ** $x&quot;, where &quot;e&quot; is Euler's number.</p> <p>This method was added in v0.20 of Math::BigRat (May 2007).</p> <p>See also &quot;<b>blog()</b>&quot;.</p> </dd> 
<dt><b>bnok()</b></dt> 
<dd>See &quot;<b>bnok()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bperm()</b></dt> 
<dd>See &quot;<b>bperm()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bfac()</b></dt> 
<dd> <pre>    $x-&gt;bfac();
    </pre> <p>Calculates the factorial of $x. For instance:</p>  <pre>    print Math::BigRat-&gt;new('3/1')-&gt;bfac(), &quot;\n&quot;;   # 1*2*3
    print Math::BigRat-&gt;new('5/1')-&gt;bfac(), &quot;\n&quot;;   # 1*2*3*4*5
    </pre> <p>Works currently only for integers.</p> </dd> 
<dt><b>band()</b></dt> 
<dd> <pre>    $x-&gt;band($y);               # bitwise and
    </pre> </dd> 
<dt><b>bior()</b></dt> 
<dd> <pre>    $x-&gt;bior($y);               # bitwise inclusive or
    </pre> </dd> 
<dt><b>bxor()</b></dt> 
<dd> <pre>    $x-&gt;bxor($y);               # bitwise exclusive or
    </pre> </dd> 
<dt><b>bnot()</b></dt> 
<dd> <pre>    $x-&gt;bnot();                 # bitwise not (two's complement)
    </pre> </dd> 
<dt><b>bfloor()</b></dt> 
<dd> <pre>    $x-&gt;bfloor();
    </pre> <p>Round $x towards minus infinity, i.e., set $x to the largest integer less than or equal to $x.</p> </dd> 
<dt><b>bceil()</b></dt> 
<dd> <pre>    $x-&gt;bceil();
    </pre> <p>Round $x towards plus infinity, i.e., set $x to the smallest integer greater than or equal to $x.</p> </dd> 
<dt><b>bint()</b></dt> 
<dd> <pre>    $x-&gt;bint();
    </pre> <p>Round $x towards zero.</p> </dd> 
<dt><b>bgcd()</b></dt> 
<dd> <pre>    $x -&gt; bgcd($y);             # GCD of $x and $y
    $x -&gt; bgcd($y, $z, ...);    # GCD of $x, $y, $z, ...
    </pre> <p>Returns the greatest common divisor (GCD), which is the number with the largest absolute value such that $x/$gcd, $y/$gcd, ... is an integer. For example, when the operands are 4/5 and 6/5, the GCD is 2/5. This is a generalisation of the ordinary GCD for integers. See &quot;<b>gcd()</b>&quot; in Math::BigInt.</p> </dd> 
<dt><b>digit()</b></dt> 
<dd> <pre>    print Math::BigRat-&gt;new('123/1')-&gt;digit(1);     # 1
    print Math::BigRat-&gt;new('123/1')-&gt;digit(-1);    # 3
    </pre> <p>Return the N'ths digit from X when X is an integer value.</p> </dd> 
<dt><b>length()</b></dt> 
<dd> <pre>    $len = $x-&gt;length();
    </pre> <p>Return the length of $x in digits for integer values.</p> </dd> 
<dt><b>parts()</b></dt> 
<dd> <pre>    ($n, $d) = $x-&gt;parts();
    </pre> <p>Return a list consisting of (signed) numerator and (unsigned) denominator as BigInts.</p> </dd> 
<dt><b>dparts()</b></dt> 
<dd>Returns the integer part and the fraction part.</dd> 
<dt><b>fparts()</b></dt> 
<dd>Returns the smallest possible numerator and denominator so that the numerator divided by the denominator gives back the original value. For finite numbers, both values are integers. Mnemonic: fraction.</dd> 
<dt><b>numerator()</b></dt> 
<dd> <pre>    $n = $x-&gt;numerator();
    </pre> <p>Returns a copy of the numerator (the part above the line) as signed BigInt.</p> </dd> 
<dt><b>denominator()</b></dt> 
<dd> <pre>    $d = $x-&gt;denominator();
    </pre> <p>Returns a copy of the denominator (the part under the line) as positive BigInt.</p> </dd>
</dl> <h3>String conversion methods</h3>
<dl> 
<dt><b>bstr()</b></dt> 
<dd> <pre>    my $x = Math::BigRat-&gt;new('8/4');
    print $x-&gt;bstr(), &quot;\n&quot;;             # prints 1/2
    </pre> <p>Returns a string representing the number.</p> </dd> 
<dt><b>bnstr()</b></dt> 
<dd>See &quot;<b>bnstr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bestr()</b></dt> 
<dd>See &quot;<b>bestr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>bdstr()</b></dt> 
<dd>See &quot;<b>bdstr()</b>&quot; in Math::BigInt.</dd> 
<dt><b>to_bytes()</b></dt> 
<dd>See &quot;<b>to_bytes()</b>&quot; in Math::BigInt.</dd> 
<dt><b>to_ieee754()</b></dt> 
<dd>See &quot;<b>to_ieee754()</b>&quot; in Math::BigFloat.</dd> 
<dt><b>as_hex()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;new('13');
    print $x-&gt;as_hex(), &quot;\n&quot;;               # '0xd'
    </pre> <p>Returns the BigRat as hexadecimal string. Works only for integers.</p> </dd> 
<dt><b>as_oct()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;new('13');
    print $x-&gt;as_oct(), &quot;\n&quot;;               # '015'
    </pre> <p>Returns the BigRat as octal string. Works only for integers.</p> </dd> 
<dt><b>as_bin()</b></dt> 
<dd> <pre>    $x = Math::BigRat-&gt;new('13');
    print $x-&gt;as_bin(), &quot;\n&quot;;               # '0x1101'
    </pre> <p>Returns the BigRat as binary string. Works only for integers.</p> </dd> 
<dt><b>numify()</b></dt> 
<dd> <pre>    my $y = $x-&gt;numify();
    </pre> <p>Returns the object as a scalar. This will lose some data if the object cannot be represented by a normal Perl scalar (integer or float), so use &quot;<b>as_int()</b>&quot; or &quot;<b>as_float()</b>&quot; instead.</p> <p>This routine is automatically used whenever a scalar is required:</p>  <pre>    my $x = Math::BigRat-&gt;new('3/1');
    @array = (0, 1, 2, 3);
    $y = $array[$x];                # set $y to 3
    </pre> </dd> 
<dt><b>config()</b></dt> 
<dd> <pre>    Math::BigRat-&gt;config(&quot;trap_nan&quot; =&gt; 1);      # set
    $accu = Math::BigRat-&gt;config(&quot;accuracy&quot;);   # get
    </pre> <p>Set or get configuration parameter values. Read-only parameters are marked as RO. Read-write parameters are marked as RW. The following parameters are supported.</p>  <pre>    Parameter       RO/RW   Description
                            Example
    ============================================================
    lib             RO      Name of the math backend library
                            Math::BigInt::Calc
    lib_version     RO      Version of the math backend library
                            0.30
    class           RO      The class of config you just called
                            Math::BigRat
    version         RO      version number of the class you used
                            0.10
    upgrade         RW      To which class numbers are upgraded
                            undef
    downgrade       RW      To which class numbers are downgraded
                            undef
    precision       RW      Global precision
                            undef
    accuracy        RW      Global accuracy
                            undef
    round_mode      RW      Global round mode
                            even
    div_scale       RW      Fallback accuracy for div, sqrt etc.
                            40
    trap_nan        RW      Trap NaNs
                            undef
    trap_inf        RW      Trap +inf/-inf
                            undef
    </pre> </dd>
</dl> <h2>NUMERIC LITERALS</h2>
<p>After &quot;use Math::BigRat ':constant'&quot; all numeric literals in the given scope are converted to &quot;Math::BigRat&quot; objects. This conversion happens at compile time. Every non-integer is convert to a NaN.</p>
<p>For example,</p>

<pre>    perl -MMath::BigRat=:constant -le 'print 2**150'
</pre>
<p>prints the exact value of &quot;2**150&quot;. Note that without conversion of constants to objects the expression &quot;2**150&quot; is calculated using Perl scalars, which leads to an inaccurate result.</p>
<p>Please note that strings are not affected, so that</p>

<pre>    use Math::BigRat qw/:constant/;
    $x = &quot;1234567890123456789012345678901234567890&quot;
            + &quot;123456789123456789&quot;;
</pre>
<p>does give you what you expect. You need an explicit Math::BigRat-&gt;<b>new()</b> around at least one of the operands. You should also quote large constants to prevent loss of precision:</p>

<pre>    use Math::BigRat;
    $x = Math::BigRat-&gt;new(&quot;1234567889123456789123456789123456789&quot;);
</pre>
<p>Without the quotes Perl first converts the large number to a floating point constant at compile time, and then converts the result to a Math::BigRat object at run time, which results in an inaccurate result.</p> <h3>Hexadecimal, octal, and binary floating point literals</h3>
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
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-math-bigint at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=Math-BigInt&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Math::BigInt
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;https://github.com/pjacklam/p5-Math-BigInt&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=Math-BigInt&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Math-BigInt&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=Math-BigInt&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Math::BigInt and Math::BigFloat as well as the backend libraries Math::BigInt::FastCalc, Math::BigInt::GMP, and Math::BigInt::Pari, Math::BigInt::GMPz, and Math::BigInt::BitVect.</p>
<p>The pragmas bigint, bigfloat, and bigrat might also be of interest. In addition there is the bignum pragma which does upgrading and downgrading.</p> <h2>AUTHORS</h2>
<ul> <li>Tels &lt;http://bloodgate.com/&gt; 2001-2009.</li> <li>Maintained by Peter John Acklam &lt;pjacklam@gmail.com&gt; 2011-</li>
</ul>
