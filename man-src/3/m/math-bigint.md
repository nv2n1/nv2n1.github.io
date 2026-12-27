---
title: "Math::BigInt(3)"
name: "math-bigint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigint/"
description: "Math::BigInt – arbitrary size integer math package"
---

<p>Math::BigInt – arbitrary size integer math package</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::BigInt;
  # or make it faster with huge numbers: install (optional)
  # Math::BigInt::GMP and always use (it falls back to
  # pure Perl if the GMP library is not installed):
  # (See also the L&lt;/Math Library&gt; section!)
  # to warn if Math::BigInt::GMP cannot be found, use
  use Math::BigInt lib =&gt; 'GMP';
  # to suppress the warning if Math::BigInt::GMP cannot be found, use
  # use Math::BigInt try =&gt; 'GMP';
  # to die if Math::BigInt::GMP cannot be found, use
  # use Math::BigInt only =&gt; 'GMP';
  # Configuration methods (may be used as class methods and instance methods)
  Math::BigInt-&gt;accuracy($n);       # set accuracy
  Math::BigInt-&gt;accuracy();         # get accuracy
  Math::BigInt-&gt;precision($n);      # set precision
  Math::BigInt-&gt;precision();        # get precision
  Math::BigInt-&gt;round_mode($m);     # set rounding mode, must be
                                    # 'even', 'odd', '+inf', '-inf',
                                    # 'zero', 'trunc', or 'common'
  Math::BigInt-&gt;round_mode();       # get class rounding mode
  Math::BigInt-&gt;div_scale($n);      # set fallback accuracy
  Math::BigInt-&gt;div_scale();        # get fallback accuracy
  Math::BigInt-&gt;trap_inf($b);       # trap infinities or not
  Math::BigInt-&gt;trap_inf();         # get trap infinities status
  Math::BigInt-&gt;trap_nan($b);       # trap NaNs or not
  Math::BigInt-&gt;trap_nan();         # get trap NaNs status
  Math::BigInt-&gt;config($par, $val); # set configuration parameter
  Math::BigInt-&gt;config($par);       # get configuration parameter
  Math::BigInt-&gt;config();           # get hash with configuration
  Math::BigFloat-&gt;config("lib");    # get name of backend library
  # Generic constructor method (always returns a new object)
  $x = Math::BigInt-&gt;new($str);             # defaults to 0
  $x = Math::BigInt-&gt;new('256');            # from decimal
  $x = Math::BigInt-&gt;new('0256');           # from decimal
  $x = Math::BigInt-&gt;new('0xcafe');         # from hexadecimal
  $x = Math::BigInt-&gt;new('0x1.fap+7');      # from hexadecimal
  $x = Math::BigInt-&gt;new('0o377');          # from octal
  $x = Math::BigInt-&gt;new('0o1.35p+6');      # from octal
  $x = Math::BigInt-&gt;new('0b101');          # from binary
  $x = Math::BigInt-&gt;new('0b1.101p+3');     # from binary
  # Specific constructor methods (no prefix needed; when used as
  # instance method, the value is assigned to the invocand)
  $x = Math::BigInt-&gt;from_dec('234');       # from decimal
  $x = Math::BigInt-&gt;from_hex('cafe');      # from hexadecimal
  $x = Math::BigInt-&gt;from_hex('1.fap+7');   # from hexadecimal
  $x = Math::BigInt-&gt;from_oct('377');       # from octal
  $x = Math::BigInt-&gt;from_oct('1.35p+6');   # from octal
  $x = Math::BigInt-&gt;from_bin('1101');      # from binary
  $x = Math::BigInt-&gt;from_bin('1.101p+3');  # from binary
  $x = Math::BigInt-&gt;from_bytes($bytes);    # from byte string
  $x = Math::BigInt-&gt;from_base('why', 36);  # from any base
  $x = Math::BigInt-&gt;from_base_num([1, 0], 2);  # from any base
  $x = Math::BigInt-&gt;from_ieee754($b, $fmt);    # from IEEE-754 bytes
  $x = Math::BigInt-&gt;bzero();               # create a +0
  $x = Math::BigInt-&gt;bone();                # create a +1
  $x = Math::BigInt-&gt;bone('-');             # create a -1
  $x = Math::BigInt-&gt;binf();                # create a +inf
  $x = Math::BigInt-&gt;binf('-');             # create a -inf
  $x = Math::BigInt-&gt;bnan();                # create a Not-A-Number
  $x = Math::BigInt-&gt;bpi();                 # returns pi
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
  $x-&gt;bsstr();            # string in scientific notation with integers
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
<p>Math::BigInt provides support for arbitrary precision integers. Overloading is also provided for Perl operators.</p> <h3>Input</h3>
<p>Input values to these routines may be any scalar number or string that looks like a number and represents an integer. Anything that is accepted by Perl as a literal numeric constant should be accepted by this module, except that finite non-integers return NaN.</p>
<ul> <li>Leading and trailing whitespace is ignored.</li> <li>Leading zeros are ignored, except for floating point numbers with a binary exponent, in which case the number is interpreted as an octal floating point number. For example, &quot;01.4p+0&quot; gives 1.5, &quot;00.4p+0&quot; gives 0.5, but &quot;0.4p+0&quot; gives a NaN. And while &quot;0377&quot; gives 255, &quot;0377p0&quot; gives 255.</li> <li>If the string has a &quot;0x&quot; or &quot;0X&quot; prefix, it is interpreted as a hexadecimal number.</li> <li>If the string has a &quot;0o&quot; or &quot;0O&quot; prefix, it is interpreted as an octal number. A floating point literal with a &quot;0&quot; prefix is also interpreted as an octal number.</li> <li>If the string has a &quot;0b&quot; or &quot;0B&quot; prefix, it is interpreted as a binary number.</li> <li>Underline characters are allowed in the same way as they are allowed in literal numerical constants.</li> <li>If the string can not be interpreted, or does not represent a finite integer, NaN is returned.</li> <li>For hexadecimal, octal, and binary floating point numbers, the exponent must be separated from the significand (mantissa) by the letter &quot;p&quot; or &quot;P&quot;, not &quot;e&quot; or &quot;E&quot; as with decimal numbers.</li>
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
</pre>
<p>Input given as scalar numbers might lose precision. Quote your input to ensure that no digits are lost:</p>

<pre>    $x = Math::BigInt-&gt;new( 56789012345678901234 );   # bad
    $x = Math::BigInt-&gt;new('56789012345678901234');   # good
</pre>
<p>Currently, &quot;Math::BigInt-&quot;<b>new()</b>&gt; (no input argument) and &quot;Math::BigInt-&quot;new(&quot;&quot;)&gt; return 0. This might change in the future, so always use the following explicit forms to get a zero:</p>

<pre>    $zero = Math::BigInt-&gt;bzero();
</pre> <h3>Output</h3>
<p>Output values are usually Math::BigInt objects.</p>
<p>Boolean operators &quot;<b>is_zero()</b>&quot;, &quot;<b>is_one()</b>&quot;, &quot;<b>is_inf()</b>&quot;, etc. return true or false.</p>
<p>Comparison operators &quot;<b>bcmp()</b>&quot; and &quot;<b>bacmp()</b>&quot;) return -1, 0, 1, or undef.</p> <h2>METHODS</h2> <h3>Configuration methods</h3>
<p>Each of the methods below (except &quot;<b>config()</b>&quot;, &quot;<b>accuracy()</b>&quot; and &quot;<b>precision()</b>&quot;) accepts three additional parameters. These arguments $A, $P and $R are &quot;accuracy&quot;, &quot;precision&quot; and &quot;round_mode&quot;. Please see the section about &quot;ACCURACY AND PRECISION&quot; for more information.</p>
<p>Setting a class variable effects all object instance that are created afterwards.</p>
<dl> 
<dt><b>accuracy()</b></dt> 
<dd> <pre>    Math::BigInt-&gt;accuracy(5);      # set class accuracy
    $x-&gt;accuracy(5);                # set instance accuracy
    $A = Math::BigInt-&gt;accuracy();  # get class accuracy
    $A = $x-&gt;accuracy();            # get instance accuracy
    </pre> <p>Set or get the accuracy, i.e., the number of significant digits. The accuracy must be an integer. If the accuracy is set to &quot;undef&quot;, no rounding is done.</p> <p>Alternatively, one can round the results explicitly using one of &quot;<b>round()</b>&quot;, &quot;<b>bround()</b>&quot; or &quot;<b>bfround()</b>&quot; or by passing the desired accuracy to the method as an additional parameter:</p>  <pre>    my $x = Math::BigInt-&gt;new(30000);
    my $y = Math::BigInt-&gt;new(7);
    print scalar $x-&gt;copy()-&gt;bdiv($y, 2);               # prints 4300
    print scalar $x-&gt;copy()-&gt;bdiv($y)-&gt;bround(2);       # prints 4300
    </pre> <p>Please see the section about &quot;ACCURACY AND PRECISION&quot; for further details.</p>  <pre>    $y = Math::BigInt-&gt;new(1234567);    # $y is not rounded
    Math::BigInt-&gt;accuracy(4);          # set class accuracy to 4
    $x = Math::BigInt-&gt;new(1234567);    # $x is rounded automatically
    print &quot;$x $y&quot;;                      # prints &quot;1235000 1234567&quot;
    print $x-&gt;accuracy();       # prints &quot;4&quot;
    print $y-&gt;accuracy();       # also prints &quot;4&quot;, since
                                #   class accuracy is 4
    Math::BigInt-&gt;accuracy(5);  # set class accuracy to 5
    print $x-&gt;accuracy();       # prints &quot;4&quot;, since instance
                                #   accuracy is 4
    print $y-&gt;accuracy();       # prints &quot;5&quot;, since no instance
                                #   accuracy, and class accuracy is 5
    </pre> <p>Note: Each class has it's own globals separated from Math::BigInt, but it is possible to subclass Math::BigInt and make the globals of the subclass aliases to the ones from Math::BigInt.</p> </dd> 
<dt><b>precision()</b></dt> 
<dd> <pre>    Math::BigInt-&gt;precision(-2);     # set class precision
    $x-&gt;precision(-2);               # set instance precision
    $P = Math::BigInt-&gt;precision();  # get class precision
    $P = $x-&gt;precision();            # get instance precision
    </pre> <p>Set or get the precision, i.e., the place to round relative to the decimal point. The precision must be a integer. Setting the precision to $P means that each number is rounded up or down, depending on the rounding mode, to the nearest multiple of 10**$P. If the precision is set to &quot;undef&quot;, no rounding is done.</p> <p>You might want to use &quot;<b>accuracy()</b>&quot; instead. With &quot;<b>accuracy()</b>&quot; you set the number of digits each result should have, with &quot;<b>precision()</b>&quot; you set the place where to round.</p> <p>Please see the section about &quot;ACCURACY AND PRECISION&quot; for further details.</p>  <pre>    $y = Math::BigInt-&gt;new(1234567);    # $y is not rounded
    Math::BigInt-&gt;precision(4);         # set class precision to 4
    $x = Math::BigInt-&gt;new(1234567);    # $x is rounded automatically
    print $x;                           # prints &quot;1230000&quot;
    </pre> <p>Note: Each class has its own globals separated from Math::BigInt, but it is possible to subclass Math::BigInt and make the globals of the subclass aliases to the ones from Math::BigInt.</p> </dd> 
<dt><b>round_mode()</b></dt> 
<dd>Set/get the rounding mode.</dd> 
<dt><b>div_scale()</b></dt> 
<dd>Set/get the fallback accuracy. This is the accuracy used when neither accuracy nor precision is set explicitly. It is used when a computation might otherwise attempt to return an infinite number of digits.</dd> 
<dt><b>trap_inf()</b></dt> 
<dd>Set/get the value determining whether infinities should cause a fatal error or not.</dd> 
<dt><b>trap_nan()</b></dt> 
<dd>Set/get the value determining whether NaNs should cause a fatal error or not.</dd> 
<dt><b>upgrade()</b></dt> 
<dd>Set/get the class for upgrading. When a computation might result in a non-integer, the operands are upgraded to this class. This is used for instance by bignum. The default is &quot;undef&quot;, i.e., no upgrading.  <pre>    # with no upgrading
    $x = Math::BigInt-&gt;new(12);
    $y = Math::BigInt-&gt;new(5);
    print $x / $y, &quot;\n&quot;;                # 2 as a Math::BigInt
    # with upgrading to Math::BigFloat
    Math::BigInt -&gt; upgrade(&quot;Math::BigFloat&quot;);
    print $x / $y, &quot;\n&quot;;                # 2.4 as a Math::BigFloat
    # with upgrading to Math::BigRat (after loading Math::BigRat)
    Math::BigInt -&gt; upgrade(&quot;Math::BigRat&quot;);
    print $x / $y, &quot;\n&quot;;                # 12/5 as a Math::BigRat
    </pre> </dd> 
<dt><b>downgrade()</b></dt> 
<dd>Set/get the class for downgrading. The default is &quot;undef&quot;, i.e., no downgrading. Downgrading is not done by Math::BigInt.</dd> 
<dt><b>modify()</b></dt> 
<dd> <pre>    $x-&gt;modify('bpowd');
    </pre> <p>This method returns 0 if the object can be modified with the given operation, or 1 if not.</p> <p>This is used for instance by Math::BigInt::Constant.</p> </dd> 
<dt><b>config()</b></dt> 
<dd> <pre>    Math::BigInt-&gt;config(&quot;trap_nan&quot; =&gt; 1);      # set
    $accu = Math::BigInt-&gt;config(&quot;accuracy&quot;);   # get
    </pre> <p>Set or get class variables. Read-only parameters are marked as RO. Read-write parameters are marked as RW. The following parameters are supported.</p>  <pre>    Parameter       RO/RW   Description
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
    div_scale       RW      Fallback accuracy for division etc.
                            40
    trap_nan        RW      Trap NaNs
                            undef
    trap_inf        RW      Trap +inf/-inf
                            undef
    </pre> </dd>
</dl> <h3>Constructor methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;new($str,$A,$P,$R);
    </pre> <p>Creates a new Math::BigInt object from a scalar or another Math::BigInt object. The input is accepted as decimal, hexadecimal (with leading '0x'), octal (with leading ('0o') or binary (with leading '0b').</p> <p>See &quot;Input&quot; for more info on accepted input formats.</p> </dd> 
<dt><b>from_dec()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;from_dec(&quot;314159&quot;);    # input is decimal
    </pre> <p>Interpret input as a decimal. It is equivalent to &quot;<b>new()</b>&quot;, but does not accept anything but strings representing finite, decimal numbers.</p> </dd> 
<dt><b>from_hex()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;from_hex(&quot;0xcafe&quot;);    # input is hexadecimal
    </pre> <p>Interpret input as a hexadecimal string. A &quot;0x&quot; or &quot;x&quot; prefix is optional. A single underscore character may be placed right after the prefix, if present, or between any two digits. If the input is invalid, a NaN is returned.</p> </dd> 
<dt><b>from_oct()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;from_oct(&quot;0775&quot;);      # input is octal
    </pre> <p>Interpret the input as an octal string and return the corresponding value. A &quot;0&quot; (zero) prefix is optional. A single underscore character may be placed right after the prefix, if present, or between any two digits. If the input is invalid, a NaN is returned.</p> </dd> 
<dt><b>from_bin()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;from_bin(&quot;0b10011&quot;);   # input is binary
    </pre> <p>Interpret the input as a binary string. A &quot;0b&quot; or &quot;b&quot; prefix is optional. A single underscore character may be placed right after the prefix, if present, or between any two digits. If the input is invalid, a NaN is returned.</p> </dd> 
<dt><b>from_bytes()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;from_bytes(&quot;\xf3\x6b&quot;);  # $x = 62315
    </pre> <p>Interpret the input as a byte string, assuming big endian byte order. The output is always a non-negative, finite integer.</p> <p>In some special cases, &quot;<b>from_bytes()</b>&quot; matches the conversion done by <b>unpack()</b>:</p>  <pre>    $b = &quot;\x4e&quot;;                             # one char byte string
    $x = Math::BigInt-&gt;from_bytes($b);       # = 78
    $y = unpack &quot;C&quot;, $b;                     # ditto, but scalar
    $b = &quot;\xf3\x6b&quot;;                         # two char byte string
    $x = Math::BigInt-&gt;from_bytes($b);       # = 62315
    $y = unpack &quot;S&gt;&quot;, $b;                    # ditto, but scalar
    $b = &quot;\x2d\xe0\x49\xad&quot;;                 # four char byte string
    $x = Math::BigInt-&gt;from_bytes($b);       # = 769673645
    $y = unpack &quot;L&gt;&quot;, $b;                    # ditto, but scalar
    $b = &quot;\x2d\xe0\x49\xad\x2d\xe0\x49\xad&quot;; # eight char byte string
    $x = Math::BigInt-&gt;from_bytes($b);       # = 3305723134637787565
    $y = unpack &quot;Q&gt;&quot;, $b;                    # ditto, but scalar
    </pre> </dd> 
<dt><b>from_ieee754()</b></dt> 
<dd> <pre>    # set $x to 314159
    $x = Math::BigInt -&gt; from_ieee754(&quot;40490fdb&quot;, &quot;binary32&quot;);
    </pre> <p>Interpret the input as a value encoded as described in IEEE754-2008. NaN is returned if the value is neither +/-infinity nor an integer.</p> <p>See &quot;<b>from_ieee754()</b>&quot; in Math::BigFloat.</p> </dd> 
<dt><b>from_base()</b></dt> 
<dd>Given a string, a base, and an optional collation sequence, interpret the string as a number in the given base. The collation sequence describes the value of each character in the string. <p>If a collation sequence is not given, a default collation sequence is used. If the base is less than or equal to 36, the collation sequence is the string consisting of the 36 characters &quot;0&quot; to &quot;9&quot; and &quot;A&quot; to &quot;Z&quot;. In this case, the letter case in the input is ignored. If the base is greater than 36, and smaller than or equal to 62, the collation sequence is the string consisting of the 62 characters &quot;0&quot; to &quot;9&quot;, &quot;A&quot; to &quot;Z&quot;, and &quot;a&quot; to &quot;z&quot;. A base larger than 62 requires the collation sequence to be specified explicitly.</p> <p>These examples show standard binary, octal, and hexadecimal conversion. All cases return 250.</p>  <pre>    $x = Math::BigInt-&gt;from_base(&quot;11111010&quot;, 2);
    $x = Math::BigInt-&gt;from_base(&quot;372&quot;, 8);
    $x = Math::BigInt-&gt;from_base(&quot;fa&quot;, 16);
    </pre> <p>When the base is less than or equal to 36, and no collation sequence is given, the letter case is ignored, so both of these also return 250:</p>  <pre>    $x = Math::BigInt-&gt;from_base(&quot;6Y&quot;, 16);
    $x = Math::BigInt-&gt;from_base(&quot;6y&quot;, 16);
    </pre> <p>When the base greater than 36, and no collation sequence is given, the default collation sequence contains both uppercase and lowercase letters, so the letter case in the input is not ignored:</p>  <pre>    $x = Math::BigInt-&gt;from_base(&quot;6S&quot;, 37);         # $x is 250
    $x = Math::BigInt-&gt;from_base(&quot;6s&quot;, 37);         # $x is 276
    $x = Math::BigInt-&gt;from_base(&quot;121&quot;, 3);         # $x is 16
    $x = Math::BigInt-&gt;from_base(&quot;XYZ&quot;, 36);        # $x is 44027
    $x = Math::BigInt-&gt;from_base(&quot;Why&quot;, 42);        # $x is 58314
    </pre> <p>The collation sequence can be any set of unique characters. These two cases are equivalent</p>  <pre>    $x = Math::BigInt-&gt;from_base(&quot;100&quot;, 2, &quot;01&quot;);   # $x is 4
    $x = Math::BigInt-&gt;from_base(&quot;|--&quot;, 2, &quot;-|&quot;);   # $x is 4
    </pre> </dd> 
<dt><b>from_base_num()</b></dt> 
<dd>Returns a new Math::BigInt object given an array of values and a base. This method is equivalent to &quot;<b>from_base()</b>&quot;, but works on numbers in an array rather than characters in a string. Unlike &quot;<b>from_base()</b>&quot;, all input values may be arbitrarily large.  <pre>    $x = Math::BigInt-&gt;from_base_num([1, 1, 0, 1], 2)     # $x is 13
    $x = Math::BigInt-&gt;from_base_num([3, 125, 39], 128)   # $x is 65191
    </pre> </dd> 
<dt><b>bzero()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;bzero();
    $x-&gt;bzero();
    </pre> <p>Returns a new Math::BigInt object representing zero. If used as an instance method, assigns the value to the invocand.</p> </dd> 
<dt><b>bone()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;bone();          # +1
    $x = Math::BigInt-&gt;bone(&quot;+&quot;);       # +1
    $x = Math::BigInt-&gt;bone(&quot;-&quot;);       # -1
    $x-&gt;bone();                         # +1
    $x-&gt;bone(&quot;+&quot;);                      # +1
    $x-&gt;bone('-');                      # -1
    </pre> <p>Creates a new Math::BigInt object representing one. The optional argument is either '-' or '+', indicating whether you want plus one or minus one. If used as an instance method, assigns the value to the invocand.</p> </dd> 
<dt><b>binf()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;binf($sign);
    </pre> <p>Creates a new Math::BigInt object representing infinity. The optional argument is either '-' or '+', indicating whether you want infinity or minus infinity. If used as an instance method, assigns the value to the invocand.</p>  <pre>    $x-&gt;binf();
    $x-&gt;binf('-');
    </pre> </dd> 
<dt><b>bnan()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;bnan();
    </pre> <p>Creates a new Math::BigInt object representing NaN (Not A Number). If used as an instance method, assigns the value to the invocand.</p>  <pre>    $x-&gt;bnan();
    </pre> </dd> 
<dt><b>bpi()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;bpi(100);        # 3
    $x-&gt;bpi(100);                       # 3
    </pre> <p>Creates a new Math::BigInt object representing PI. If used as an instance method, assigns the value to the invocand. With Math::BigInt this always returns 3.</p> <p>If upgrading is in effect, returns PI, rounded to N digits with the current rounding mode:</p>  <pre>    use Math::BigFloat;
    use Math::BigInt upgrade =&gt; &quot;Math::BigFloat&quot;;
    print Math::BigInt-&gt;bpi(3), &quot;\n&quot;;           # 3.14
    print Math::BigInt-&gt;bpi(100), &quot;\n&quot;;         # 3.1415....
    </pre> </dd> 
<dt><b>copy()</b></dt> 
<dd> <pre>    $x-&gt;copy();         # make a true copy of $x (unlike $y = $x)
    </pre> </dd> 
<dt><b>as_int()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_int();        # $y is a Math::BigInt
    </pre> <p>Returns $x as a Math::BigInt object regardless of upgrading and downgrading. If $x is finite, but not an integer, $x is truncated.</p> </dd> 
<dt><b>as_rat()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_rat();        # $y is a Math::BigRat
    </pre> <p>Returns $x a Math::BigRat object regardless of upgrading and downgrading. The invocand is not modified.</p> </dd> 
<dt><b>as_float()</b></dt> 
<dd> <pre>    $y = $x -&gt; as_float();      # $y is a Math::BigFloat
    </pre> <p>Returns $x a Math::BigFloat object regardless of upgrading and downgrading. The invocand is not modified.</p> </dd>
</dl> <h3>Boolean methods</h3>
<p>None of these methods modify the invocand object.</p>
<dl> 
<dt><b>is_zero()</b></dt> 
<dd> <pre>    $x-&gt;is_zero();              # true if $x is 0
    </pre> <p>Returns true if the invocand is zero and false otherwise.</p> </dd> 
<dt><b>is_one()</b></dt> 
<dd> <pre>    $x-&gt;is_one();               # true if $x is +1
    $x-&gt;is_one(&quot;+&quot;);            # ditto
    $x-&gt;is_one(&quot;-&quot;);            # true if $x is -1
    </pre> <p>Returns true if the invocand is one and false otherwise.</p> </dd> 
<dt><b>is_finite()</b></dt> 
<dd> <pre>    $x-&gt;is_finite();    # true if $x is not +inf, -inf or NaN
    </pre> <p>Returns true if the invocand is a finite number, i.e., it is neither +inf, -inf, nor NaN.</p> </dd> 
<dt><b>is_inf()</b></dt> 
<dd> <pre>    $x-&gt;is_inf();               # true if $x is +inf or -inf
    $x-&gt;is_inf(&quot;+&quot;);            # true if $x is +inf
    $x-&gt;is_inf(&quot;-&quot;);            # true if $x is -inf
    </pre> <p>Returns true if the invocand is infinite and false otherwise.</p> </dd> 
<dt><b>is_nan()</b></dt> 
<dd> <pre>    $x-&gt;is_nan();               # true if $x is NaN
    </pre> </dd> 
<dt><b>is_positive()</b></dt> 
 
<dt><b>is_pos()</b></dt> 
<dd> <pre>    $x-&gt;is_positive();          # true if &gt; 0
    $x-&gt;is_pos();               # ditto
    </pre> <p>Returns true if the invocand is positive and false otherwise. A &quot;NaN&quot; is neither positive nor negative.</p> </dd> 
<dt><b>is_negative()</b></dt> 
 
<dt><b>is_neg()</b></dt> 
<dd> <pre>    $x-&gt;is_negative();          # true if &lt; 0
    $x-&gt;is_neg();               # ditto
    </pre> <p>Returns true if the invocand is negative and false otherwise. A &quot;NaN&quot; is neither positive nor negative.</p> </dd> 
<dt><b>is_non_positive()</b></dt> 
<dd> <pre>    $x-&gt;is_non_positive();      # true if &lt;= 0
    </pre> <p>Returns true if the invocand is negative or zero.</p> </dd> 
<dt><b>is_non_negative()</b></dt> 
<dd> <pre>    $x-&gt;is_non_negative();      # true if &gt;= 0
    </pre> <p>Returns true if the invocand is positive or zero.</p> </dd> 
<dt><b>is_odd()</b></dt> 
<dd> <pre>    $x-&gt;is_odd();               # true if odd, false for even
    </pre> <p>Returns true if the invocand is odd and false otherwise. &quot;NaN&quot;, &quot;+inf&quot;, and &quot;-inf&quot; are neither odd nor even.</p> </dd> 
<dt><b>is_even()</b></dt> 
<dd> <pre>    $x-&gt;is_even();              # true if $x is even
    </pre> <p>Returns true if the invocand is even and false otherwise. &quot;NaN&quot;, &quot;+inf&quot;, &quot;-inf&quot; are not integers and are neither odd nor even.</p> </dd> 
<dt><b>is_int()</b></dt> 
<dd> <pre>    $x-&gt;is_int();               # true if $x is an integer
    </pre> <p>Returns true if the invocand is an integer and false otherwise. &quot;NaN&quot;, &quot;+inf&quot;, &quot;-inf&quot; are not integers.</p> </dd>
</dl> <h3>Comparison methods</h3>
<p>None of these methods modify the invocand object. Note that a &quot;NaN&quot; is neither less than, greater than, or equal to anything else, even a &quot;NaN&quot;.</p>
<dl> 
<dt><b>bcmp()</b></dt> 
<dd> <pre>    $x-&gt;bcmp($y);
    </pre> <p>Returns -1, 0, 1 depending on whether $x is less than, equal to, or grater than $y. Returns undef if any operand is a NaN.</p> </dd> 
<dt><b>bacmp()</b></dt> 
<dd> <pre>    $x-&gt;bacmp($y);
    </pre> <p>Returns -1, 0, 1 depending on whether the absolute value of $x is less than, equal to, or grater than the absolute value of $y. Returns undef if any operand is a NaN.</p> </dd> 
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
</dl> <h3>Arithmetic methods</h3>
<p>These methods modify the invocand object and returns it.</p>
<dl> 
<dt><b>bneg()</b></dt> 
<dd> <pre>    $x-&gt;bneg();
    </pre> <p>Negate the number, e.g. change the sign between '+' and '-', or between '+inf' and '-inf', respectively. Does nothing for NaN or zero.</p> </dd> 
<dt><b>babs()</b></dt> 
<dd> <pre>    $x-&gt;babs();
    </pre> <p>Set the number to its absolute value, e.g. change the sign from '-' to '+' and from '-inf' to '+inf', respectively. Does nothing for NaN or positive numbers.</p> </dd> 
<dt><b>bsgn()</b></dt> 
<dd> <pre>    $x-&gt;bsgn();
    </pre> <p>Signum function. Set the number to -1, 0, or 1, depending on whether the number is negative, zero, or positive, respectively. Does not modify NaNs.</p> </dd> 
<dt><b>bnorm()</b></dt> 
<dd> <pre>    $x-&gt;bnorm();                        # normalize (no-op)
    </pre> <p>Normalize the number. This is a no-op and is provided only for backwards compatibility.</p> </dd> 
<dt><b>binc()</b></dt> 
<dd> <pre>    $x-&gt;binc();                 # increment x by 1
    </pre> </dd> 
<dt><b>bdec()</b></dt> 
<dd> <pre>    $x-&gt;bdec();                 # decrement x by 1
    </pre> </dd> 
<dt><b>badd()</b></dt> 
<dd> <pre>    $x-&gt;badd($y);               # addition (add $y to $x)
    </pre> </dd> 
<dt><b>bsub()</b></dt> 
<dd> <pre>    $x-&gt;bsub($y);               # subtraction (subtract $y from $x)
    </pre> </dd> 
<dt><b>bmul()</b></dt> 
<dd> <pre>    $x-&gt;bmul($y);               # multiplication (multiply $x by $y)
    </pre> </dd> 
<dt><b>bdiv()</b></dt> 
<dd> <pre>    $x-&gt;bdiv($y);               # set $x to quotient
    ($q, $r) = $x-&gt;bdiv($y);    # also return remainder
    </pre> <p>The behaviour of &quot;<b>bdiv()</b>&quot; and &quot;<b>bmod()</b>&quot; is based on Perl's &quot;%&quot; operator, which is the remainder after performing floored division.</p> <p>Because of this, &quot;<b>bdiv()</b>&quot; and &quot;<b>bmod()</b>&quot; are aliases for &quot;<b>bfdiv()</b>&quot; and &quot;<b>bfmod()</b>&quot;, respectively.</p> </dd> 
<dt><b>bmod()</b></dt> 
<dd> <pre>    $x-&gt;bmod($y);               # modulus (x % y)
    </pre> <p>This is an alias for &quot;<b>bfmod()</b>&quot;.</p> </dd> 
<dt><b>bfdiv()</b></dt> 
<dd> <pre>    $x-&gt;bfdiv($y);              # return quotient
    ($q, $r) = $x-&gt;bfdiv($y);   # return quotient and remainder
    </pre> <p>Divides $x by $y by doing floored division (F-division), where the quotient is the floored (rounded towards negative infinity) quotient of the two operands. In list context, returns the quotient and the remainder. In scalar context, only the quotient is returned.</p>  <pre>    $q = floor($x / $y)         # quotient
    $r = $x - $q * $y           # remainder
    </pre> <p>With F-division, the remainder is either zero or has the same sign as the divisor.</p>  <pre>     7 /  4 =&gt; ( 1,  3)
    -7 /  4 =&gt; (-2,  1)
    -7 / -4 =&gt; ( 1, -3)
     7 / -4 =&gt; (-2, -1)
    </pre> <p>The behavior of the overloaded operator % agrees with the behavior of Perl's built-in % operator (as documented in the perlop manpage), and the equation</p>  <pre>    $x == ($x / $y) * $y + ($x % $y)
    </pre> <p>holds true for any finite $x and finite, non-zero $y.</p> <p>Perl's &quot;use integer&quot; might change the behaviour of % and / for scalars. This is because under 'use integer' Perl does what the underlying C library thinks is right, and this varies. However, &quot;use integer&quot; does not change the way things are done with Math::BigInt objects.</p> </dd> 
<dt><b>bfmod()</b></dt> 
<dd> <pre>    $x-&gt;bfmod($y);              # floored modulus (x % y)
    </pre> <p>Returns $x modulo $y, i.e., the remainder after floored division (F-division). This method is like Perl's % operator. See &quot;<b>bfdiv()</b>&quot;.</p> </dd> 
<dt><b>btdiv()</b></dt> 
<dd> <pre>    $x-&gt;btdiv($y);              # divide, set $x to quotient
    </pre> <p>Divides $x by $y by doing truncated division (T-division), where quotient is the truncated (rouneded towards zero) quotient of the two operands. In list context, returns the quotient and the remainder. The remainder is either zero or has the same sign as the first operand. In scalar context, only the quotient is returned.</p> </dd> 
<dt><b>btmod()</b></dt> 
<dd> <pre>    $x-&gt;btmod($y);              # modulus
    </pre> <p>Returns the remainer after truncated division (T-division). See &quot;<b>btdiv()</b>&quot;.</p> </dd> 
<dt><b>binv()</b></dt> 
<dd> <pre>    $x-&gt;binv();
    </pre> <p>Invert the value of $x, i.e., compute 1/$x.</p> </dd> 
<dt><b>bsqrt()</b></dt> 
<dd> <pre>    $x-&gt;bsqrt();                # calculate square root
    </pre> <p>Returns the square root truncated to an integer.</p> <p>If you want a better approximation of the square root, then use:</p>  <pre>    $x = Math::BigFloat-&gt;new(12);
    Math::BigFloat-&gt;precision(0);
    Math::BigFloat-&gt;round_mode(&quot;even&quot;);
    print $x-&gt;copy-&gt;bsqrt(),&quot;\n&quot;;           # 4
    Math::BigFloat-&gt;precision(2);
    print $x-&gt;bsqrt(),&quot;\n&quot;;                 # 3.46
    print $x-&gt;bsqrt(3),&quot;\n&quot;;                # 3.464
    </pre> </dd> 
<dt><b>bpow()</b></dt> 
<dd> <pre>    $x-&gt;bpow($y);               # power of arguments (x ** y)
    </pre> <p>Returns $x raised to the power of $y. The first two modifies $x, the last one doesn't:</p>  <pre>    print $x-&gt;bpow($i),&quot;\n&quot;;        # modifies $x
    print $x **= $i,&quot;\n&quot;;           # ditto
    print $x ** $i,&quot;\n&quot;;            # leaves $x alone
    </pre> <p>The form &quot;$x **= $y&quot; is faster than &quot;$x = $x ** $y;&quot;, though.</p> </dd> 
<dt><b>broot()</b></dt> 
<dd> <pre>    $x-&gt;broot($N);
    </pre> <p>Calculates the $N'th root of $x.</p> </dd> 
<dt><b>bmuladd()</b></dt> 
<dd> <pre>    $x-&gt;bmuladd($y,$z);
    </pre> <p>Multiply $x by $y, and then add $z to the result,</p> <p>This method was added in v1.88 of Math::BigInt.</p> </dd> 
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
<dd> <pre>    $x-&gt;bexp($accuracy);                # calculate e ** X
    </pre> <p>Calculates the expression &quot;e ** $x&quot; where &quot;e&quot; is Euler's number.</p> <p>This method was added in v1.82 of Math::BigInt (April 2007).</p> <p>See also &quot;<b>blog()</b>&quot;.</p> </dd> 
<dt><b>bilog2()</b></dt> 
<dd>Base 2 logarithm rounded down towards the nearest integer.  <pre>    $x-&gt;bilog2();               # int(log2(x)) = int(log(x)/log(2))
    </pre> <p>In list context a second argument is returned. This is 1 if the result is exact, i.e., the input is an exact power of 2, and 0 otherwise.</p> </dd> 
<dt><b>bilog10()</b></dt> 
<dd>Base 10 logarithm rounded down towards the nearest integer.  <pre>    $x-&gt;bilog10();              # int(log10(x)) = int(log(x)/log(10))
    </pre> <p>In list context a second argument is returned. This is 1 if the result is exact, i.e., the input is an exact power of 10, and 0 otherwise.</p> </dd> 
<dt><b>bclog2()</b></dt> 
<dd>Base 2 logarithm rounded up towards the nearest integer.  <pre>    $x-&gt;bclog2();               # ceil(log2(x)) = ceil(log(x)/log(2))
    </pre> <p>In list context a second argument is returned. This is 1 if the result is exact, i.e., the input is an exact power of 2, and 0 otherwise.</p> </dd> 
<dt><b>bclog10()</b></dt> 
<dd>Base 10 logarithm rounded up towards the nearest integer.  <pre>    $x-&gt;bclog10();              # ceil(log10(x)) = ceil(log(x)/log(10))
    </pre> <p>In list context a second argument is returned. This is 1 if the result is exact, i.e., the input is an exact power of 10, and 0 otherwise.</p> </dd> 
<dt><b>bnok()</b></dt> 
<dd>Combinations.  <pre>    $n-&gt;bnok($k);               # binomial coefficient n over k
    </pre> <p>Calculates the binomial coefficient n over k, also called the &quot;choose&quot; function, which is the number of ways to choose a sample of k elements from a set of n distinct objects where order does not matter and replacements are not allowed. The result is equivalent to</p>  <pre>              / n \      n!
    C(n, k) = |   | = --------  where 0 &lt;= k &lt;= n
              \ k /   k!(n-k)!
    </pre> <p>when n and k are non-negative. This method implements the full Kronenburg extension (Kronenburg, M.J. &quot;The Binomial Coefficient for Negative Arguments.&quot; 18 May 2011. http://arxiv.org/abs/1105.3689/) illustrated by the following pseudo-code:</p>  <pre>    if n &gt;= 0 and k &gt;= 0:
        return binomial(n, k)
    if k &gt;= 0:
        return (-1)^k*binomial(-n+k-1, k)
    if k &lt;= n:
        return (-1)^(n-k)*binomial(-k-1, n-k)
    else
        return 0
    </pre> <p>The behaviour is identical to the behaviour of the Maple and Mathematica function for negative integers n, k.</p> </dd> 
<dt><b>bperm()</b></dt> 
<dd>Permutations  <pre>    $n-&gt;bperm($k);
    </pre> <p>Calculates the number of ways to choose a sample of k elements from a set of n distinct objects where order does matter and replacements are not allowed.</p>  <pre>                n!
    P(n, k) = ------  where 0 &lt;= k &lt;= n
              (n-k)!
    </pre> </dd> 
<dt><b>bhyperop()</b></dt> 
 
<dt><b>hyperop()</b></dt> 
<dd> <pre>    $a -&gt; bhyperop($n, $b);         # modifies $a
    $x = $a -&gt; hyperop($n, $b);     # does not modify $a
    </pre> <p>H_n(a, b) = a[n]b is the <i>n</i>th hyperoperator,</p>  <pre>    n = 0 : succession (b + 1)
    n = 1 : addition (a + b)
    n = 2 : multiplication (a * b)
    n = 3 : exponentiation (a ** b)
    n = 4 : tetration (a ** a ** ... ** a) (b occurrences of a)
    ...
                        / b+1                     if n = 0
                        | a                       if n = 1 and b = 0
    H_n(a, b) = a[n]b = | 0                       if n = 2 and b = 0
                        | 1                       if n &gt;= 3 and b = 0
                        \ H_(n-1)(a, H_n(a, b-1)) otherwise
    </pre> <p>Note that the result can be a very large number, even for small operands. Also note that the backend library &quot;Math::BigInt::GMP&quot; silently returns the incorrect result when the numbers are larger than it can handle. It is better to use &quot;Math::BigInt::GMPz&quot; or &quot;Math::BigInt::Pari&quot;; they throw an error if they can't handle the number.</p> <p>See also &quot;<b>buparrow()</b>&quot;, &lt;https://en.wikipedia.org/wiki/Hyperoperation&gt;.</p> </dd> 
<dt><b>buparrow()</b></dt> 
 
<dt><b>uparrow()</b></dt> 
<dd> <pre>    $a -&gt; buparrow($n, $b);         # modifies $a
    $x = $a -&gt; uparrow($n, $b);     # does not modify $a
    </pre> <p>This method implements Knuth's up-arrow notation, where $n is a non-negative integer representing the number of up-arrows. $n = 0 gives multiplication, $n = 1 gives exponentiation, $n = 2 gives tetration, $n = 3 gives hexation etc. The following illustrates the relation between the first values of $n.</p> <p>The &quot;<b>buparrow()</b>&quot; method is equivalent to the &quot;<b>bhyperop()</b>&quot; method with an offset of two. The following two give the same result:</p>  <pre>    $x -&gt; buparrow($n, $b);
    $x -&gt; bhyperop($n + 2, $b);
    </pre> <p>See also &quot;<b>bhyperop()</b>&quot;, &lt;https://en.wikipedia.org/wiki/Knuth%27s_up-arrow_notation&gt;.</p> </dd> 
<dt><b>backermann()</b></dt> 
 
<dt><b>ackermann()</b></dt> 
<dd> <pre>    $m -&gt; backermann($n);           # modifies $a
    $x = $m -&gt; ackermann($n);       # does not modify $a
    </pre> <p>This method implements the Ackermann function:</p>  <pre>             / n + 1              if m = 0
   A(m, n) = | A(m-1, 1)          if m &gt; 0 and n = 0
             \ A(m-1, A(m, n-1))  if m &gt; 0 and n &gt; 0
    </pre> <p>Its value grows rapidly, even for small inputs. For example, A(4, 2) is an integer of 19729 decimal digits.</p> <p>See https://en.wikipedia.org/wiki/Ackermann_function</p> </dd> 
<dt><b>bsin()</b></dt> 
<dd> <pre>    my $x = Math::BigInt-&gt;new(1);
    print $x-&gt;bsin(100), &quot;\n&quot;;
    </pre> <p>Calculate the sine of $x, modifying $x in place.</p> <p>In Math::BigInt, unless upgrading is in effect, the result is truncated to an integer.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>bcos()</b></dt> 
<dd> <pre>    my $x = Math::BigInt-&gt;new(1);
    print $x-&gt;bcos(100), &quot;\n&quot;;
    </pre> <p>Calculate the cosine of $x, modifying $x in place.</p> <p>In Math::BigInt, unless upgrading is in effect, the result is truncated to an integer.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>batan()</b></dt> 
<dd> <pre>    my $x = Math::BigFloat-&gt;new(0.5);
    print $x-&gt;batan(100), &quot;\n&quot;;
    </pre> <p>Calculate the arcus tangens of $x, modifying $x in place.</p> <p>In Math::BigInt, unless upgrading is in effect, the result is truncated to an integer.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>batan2()</b></dt> 
<dd> <pre>    my $x = Math::BigInt-&gt;new(1);
    my $y = Math::BigInt-&gt;new(1);
    print $y-&gt;batan2($x), &quot;\n&quot;;
    </pre> <p>Calculate the arcus tangens of $y divided by $x, modifying $y in place.</p> <p>In Math::BigInt, unless upgrading is in effect, the result is truncated to an integer.</p> <p>This method was added in v1.87 of Math::BigInt (June 2007).</p> </dd> 
<dt><b>bfac()</b></dt> 
<dd> <pre>    $x-&gt;bfac();             # factorial of $x
    </pre> <p>Returns the factorial of $x, i.e., $x*($x-1)*($x-2)*...*2*1, the product of all positive integers up to and including $x. $x must be &gt; -1. The factorial of N is commonly written as N!, or N!1, when using the multifactorial notation.</p> </dd> 
<dt><b>bdfac()</b></dt> 
<dd> <pre>    $x-&gt;bdfac();                # double factorial of $x
    </pre> <p>Returns the double factorial of $x, i.e., $x*($x-2)*($x-4)*... $x must be &gt; -2. The double factorial of N is commonly written as N!!, or N!2, when using the multifactorial notation.</p> </dd> 
<dt><b>btfac()</b></dt> 
<dd> <pre>    $x-&gt;btfac();            # triple factorial of $x
    </pre> <p>Returns the triple factorial of $x, i.e., $x*($x-3)*($x-6)*... $x must be &gt; -3. The triple factorial of N is commonly written as N!!!, or N!3, when using the multifactorial notation.</p> </dd> 
<dt><b>bmfac()</b></dt> 
<dd> <pre>    $x-&gt;bmfac($k);          # $k'th multifactorial of $x
    </pre> <p>Returns the multi-factorial of $x, i.e., $x*($x-$k)*($x-2*$k)*... $x must be &gt; -$k. The multi-factorial of N is commonly written as N!K.</p> </dd> 
<dt><b>bfib()</b></dt> 
<dd> <pre>    $F = $n-&gt;bfib();            # a single Fibonacci number
    @F = $n-&gt;bfib();            # a list of Fibonacci numbers
    </pre> <p>In scalar context, returns a single Fibonacci number. In list context, returns a list of Fibonacci numbers. The invocand is the last element in the output.</p> <p>The Fibonacci sequence is defined by</p>  <pre>    F(0) = 0
    F(1) = 1
    F(n) = F(n-1) + F(n-2)
    </pre> <p>In list context, F(0) and F(n) is the first and last number in the output, respectively. For example, if $n is 12, then &quot;@F = $n-&gt;bfib()&quot; returns the following values, F(0) to F(12):</p>  <pre>    0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144
    </pre> <p>The sequence can also be extended to negative index n using the re-arranged recurrence relation</p>  <pre>    F(n-2) = F(n) - F(n-1)
    </pre> <p>giving the bidirectional sequence</p>  <pre>       n  -7  -6  -5  -4  -3  -2  -1   0   1   2   3   4   5   6   7
    F(n)  13  -8   5  -3   2  -1   1   0   1   1   2   3   5   8  13
    </pre> <p>If $n is -12, the following values, F(0) to F(12), are returned:</p>  <pre>    0, 1, -1, 2, -3, 5, -8, 13, -21, 34, -55, 89, -144
    </pre> </dd> 
<dt><b>blucas()</b></dt> 
<dd> <pre>    $F = $n-&gt;blucas();          # a single Lucas number
    @F = $n-&gt;blucas();          # a list of Lucas numbers
    </pre> <p>In scalar context, returns a single Lucas number. In list context, returns a list of Lucas numbers. The invocand is the last element in the output.</p> <p>The Lucas sequence is defined by</p>  <pre>    L(0) = 2
    L(1) = 1
    L(n) = L(n-1) + L(n-2)
    </pre> <p>In list context, L(0) and L(n) is the first and last number in the output, respectively. For example, if $n is 12, then &quot;@L = $n-&gt;blucas()&quot; returns the following values, L(0) to L(12):</p>  <pre>    2, 1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199, 322
    </pre> <p>The sequence can also be extended to negative index n using the re-arranged recurrence relation</p>  <pre>    L(n-2) = L(n) - L(n-1)
    </pre> <p>giving the bidirectional sequence</p>  <pre>       n  -7  -6  -5  -4  -3  -2  -1   0   1   2   3   4   5   6   7
    L(n)  29 -18  11  -7   4  -3   1   2   1   3   4   7  11  18  29
    </pre> <p>If $n is -12, the following values, L(0) to L(-12), are returned:</p>  <pre>    2, 1, -3, 4, -7, 11, -18, 29, -47, 76, -123, 199, -322
    </pre> </dd> 
<dt><b>blsft()</b></dt> 
<dd>Left shift.  <pre>    $x-&gt;blsft($n);              # left shift $n places in base 2
    $x-&gt;blsft($n, $b);          # left shift $n places in base $b
    </pre> <p>The latter is equivalent to</p>  <pre>    $x -&gt; bmul($b -&gt; copy() -&gt; bpow($n));
    </pre> </dd> 
<dt><b>brsft()</b></dt> 
<dd>Right shift.  <pre>    $x-&gt;brsft($n);              # right shift $n places in base 2
    $x-&gt;brsft($n, $b);          # right shift $n places in base $b
    </pre> <p>The latter is equivalent to</p>  <pre>    $x -&gt; bdiv($b -&gt; copy() -&gt; bpow($n));
    </pre> </dd>
</dl> <h3>Bitwise methods</h3>
<p>For all bitwise methods, the operands are truncated to integers, i.e., rounded towards zero, if necessary, before the method is applied. The bitwise methods never upgrade, and they always return an integer.</p>
<dl> 
<dt><b>bblsft()</b></dt> 
<dd>Bitwise left shift. This is equivalent to Perl's &quot;&lt;&lt;&quot; operator.  <pre>    $x -&gt; bblsft($n);           # left shift $n places in base 2
    </pre> <p>If $n is negative, the shifting is done in the opposite direction, so these two are equivalent for all $x and $n</p>  <pre>    $y = $x -&gt; bblsft($n);
    $y = $x -&gt; bbrsft(-$n);
    </pre> <p>and also equivalent to</p>  <pre>    $y = $x -&gt; bmul(ref($x) -&gt; new(2) -&gt; bpow($n));   # if $n &gt; 0
    $y = $x -&gt; bdiv(ref($x) -&gt; new(2) -&gt; bpow($n));   # if $n &lt; 0
    </pre> </dd> 
<dt><b>bbrsft()</b></dt> 
<dd>Bitwise right shift. This is equivalent to Perl's &quot;&gt;&gt;&quot; operator.  <pre>    $x -&gt; bbrsft($n);           # right shift $n places in base 2
    </pre> <p>If $n is negative, the shifting is done in the opposite direction, so these two are equivalent for all $x and $n</p>  <pre>    $y = $x -&gt; bbrsft($n);
    $y = $x -&gt; bblsft(-$n);
    </pre> <p>and also equivalent to</p>  <pre>    $y = $x -&gt; bdiv(ref($x) -&gt; new(2) -&gt; bpow($n));   # if $n &gt; 0
    $y = $x -&gt; bmul(ref($x) -&gt; new(2) -&gt; bpow(-$n));  # if $n &lt; 0
    </pre> </dd> 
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
    </pre> <p>Two's complement (bitwise not). This is equivalent to, but faster than,</p>  <pre>    $x-&gt;binc()-&gt;bneg();
    </pre> </dd>
</dl> <h3>Rounding methods</h3>
<dl> 
<dt><b>round()</b></dt> 
<dd> <pre>    $x-&gt;round($A,$P,$round_mode);
    </pre> <p>Round $x to accuracy $A or precision $P using the round mode $round_mode.</p> </dd> 
<dt><b>bround()</b></dt> 
<dd> <pre>    $x-&gt;bround($N);               # accuracy: preserve $N digits
    </pre> <p>Rounds $x to an accuracy of $N digits.</p> </dd> 
<dt><b>bfround()</b></dt> 
<dd> <pre>    $x-&gt;bfround($N);
    </pre> <p>Rounds to a multiple of 10**$N. Examples:</p>  <pre>    Input            N          Result
    123456.123456    3          123500
    123456.123456    2          123450
    123456.123456   -2          123456.12
    123456.123456   -3          123456.123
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
</dl> <h3>Other mathematical methods</h3>
<dl> 
<dt><b>bgcd()</b></dt> 
<dd> <pre>    $x -&gt; bgcd($y);             # GCD of $x and $y
    $x -&gt; bgcd($y, $z, ...);    # GCD of $x, $y, $z, ...
    </pre> <p>Returns the greatest common divisor (GCD), which is the largest positive integer that divides each of the operands.</p> </dd> 
<dt><b>blcm()</b></dt> 
<dd> <pre>    $x -&gt; blcm($y);             # LCM of $x and $y
    $x -&gt; blcm($y, $z, ...);    # LCM of $x, $y, $z, ...
    </pre> <p>Returns the least common multiple (LCM).</p> </dd>
</dl> <h3>Object property methods</h3>
<dl> 
<dt><b>sign()</b></dt> 
<dd> <pre>    $x-&gt;sign();
    </pre> <p>Return the sign, of $x, meaning either &quot;+&quot;, &quot;-&quot;, &quot;-inf&quot;, &quot;+inf&quot; or NaN.</p> <p>If you want $x to have a certain sign, use one of the following methods:</p>  <pre>    $x-&gt;babs();                 # '+'
    $x-&gt;babs()-&gt;bneg();         # '-'
    $x-&gt;bnan();                 # 'NaN'
    $x-&gt;binf();                 # '+inf'
    $x-&gt;binf('-');              # '-inf'
    </pre> </dd> 
<dt><b>digit()</b></dt> 
<dd> <pre>    $x-&gt;digit($n);       # return the nth digit, counting from right
    </pre> <p>If $n is negative, returns the digit counting from left.</p> </dd> 
<dt><b>bdigitsum()</b></dt> 
<dd> <pre>    $x-&gt;bdigitsum();
    </pre> <p>Computes the sum of the base 10 digits and assigns the result to the invocand.</p> </dd> 
<dt><b>digitsum()</b></dt> 
<dd> <pre>    $x-&gt;digitsum();
    </pre> <p>Computes the sum of the base 10 digits and returns it.</p> </dd> 
<dt><b>length()</b></dt> 
<dd> <pre>    $x-&gt;length();
    ($xl, $fl) = $x-&gt;length();
    </pre> <p>Returns the number of digits in the decimal representation of the number. In list context, returns the length of the integer and fraction part. For Math::BigInt objects, the length of the fraction part is always 0.</p> <p>The following probably doesn't do what you expect:</p>  <pre>    $c = Math::BigInt-&gt;new(123);
    print $c-&gt;length(),&quot;\n&quot;;                # prints 30
    </pre> <p>It prints both the number of digits in the number and in the fraction part since print calls &quot;<b>length()</b>&quot; in list context. Use something like:</p>  <pre>    print scalar $c-&gt;length(),&quot;\n&quot;;         # prints 3
    </pre> </dd> 
<dt><b>mantissa()</b></dt> 
<dd> <pre>    $x-&gt;mantissa();
    </pre> <p>Return the signed mantissa of $x as a Math::BigInt.</p> </dd> 
<dt><b>exponent()</b></dt> 
<dd> <pre>    $x-&gt;exponent();
    </pre> <p>Return the exponent of $x as a Math::BigInt.</p> </dd> 
<dt><b>parts()</b></dt> 
<dd> <pre>    $x-&gt;parts();
    </pre> <p>Returns the significand (mantissa) and the exponent as integers. In Math::BigFloat, both are returned as Math::BigInt objects.</p> </dd> 
<dt><b>sparts()</b></dt> 
<dd>Returns the significand (mantissa) and the exponent as integers. In scalar context, only the significand is returned. The significand is the integer with the smallest absolute value. The output of &quot;<b>sparts()</b>&quot; corresponds to the output from &quot;<b>bsstr()</b>&quot;. <p>In Math::BigInt, this method is identical to &quot;<b>parts()</b>&quot;.</p> </dd> 
<dt><b>nparts()</b></dt> 
<dd>Returns the significand (mantissa) and exponent corresponding to normalized notation. In scalar context, only the significand is returned. For finite non-zero numbers, the significand's absolute value is greater than or equal to 1 and less than 10. The output of &quot;<b>nparts()</b>&quot; corresponds to the output from &quot;<b>bnstr()</b>&quot;. In Math::BigInt, if the significand can not be represented as an integer, upgrading is performed or NaN is returned.</dd> 
<dt><b>eparts()</b></dt> 
<dd>Returns the significand (mantissa) and exponent corresponding to engineering notation. In scalar context, only the significand is returned. For finite non-zero numbers, the significand's absolute value is greater than or equal to 1 and less than 1000, and the exponent is a multiple of 3. The output of &quot;<b>eparts()</b>&quot; corresponds to the output from &quot;<b>bestr()</b>&quot;. In Math::BigInt, if the significand can not be represented as an integer, upgrading is performed or NaN is returned.</dd> 
<dt><b>dparts()</b></dt> 
<dd>Returns the integer part and the fraction part. If the fraction part can not be represented as an integer, upgrading is performed or NaN is returned. The output of &quot;<b>dparts()</b>&quot; corresponds to the output from &quot;<b>bdstr()</b>&quot;.</dd> 
<dt><b>fparts()</b></dt> 
<dd>Returns the smallest possible numerator and denominator so that the numerator divided by the denominator gives back the original value. For finite numbers, both values are integers. Mnemonic: fraction.</dd> 
<dt><b>numerator()</b></dt> 
<dd>Together with &quot;<b>denominator()</b>&quot;, returns the smallest integers so that the numerator divided by the denominator reproduces the original value. With Math::BigInt, &quot;<b>numerator()</b>&quot; simply returns a copy of the invocand.</dd> 
<dt><b>denominator()</b></dt> 
<dd>Together with &quot;<b>numerator()</b>&quot;, returns the smallest integers so that the numerator divided by the denominator reproduces the original value. With Math::BigInt, &quot;<b>denominator()</b>&quot; always returns either a 1 or a NaN.</dd>
</dl> <h3>String conversion methods</h3>
<dl> 
<dt><b>bstr()</b></dt> 
<dd>Returns a string representing the number using decimal notation. In Math::BigFloat, the output is zero padded according to the current accuracy or precision, if any of those are defined.</dd> 
<dt><b>bsstr()</b></dt> 
<dd>Returns a string representing the number using scientific notation where both the significand (mantissa) and the exponent are integers. The output corresponds to the output from &quot;<b>sparts()</b>&quot;.  <pre>      123 is returned as &quot;123e+0&quot;
     1230 is returned as &quot;123e+1&quot;
    12300 is returned as &quot;123e+2&quot;
    12000 is returned as &quot;12e+3&quot;
    10000 is returned as &quot;1e+4&quot;
    </pre> </dd> 
<dt><b>bnstr()</b></dt> 
<dd>Returns a string representing the number using normalized notation, the most common variant of scientific notation. For finite non-zero numbers, the absolute value of the significand is greater than or equal to 1 and less than 10. The output corresponds to the output from &quot;<b>nparts()</b>&quot;.  <pre>      123 is returned as &quot;1.23e+2&quot;
     1230 is returned as &quot;1.23e+3&quot;
    12300 is returned as &quot;1.23e+4&quot;
    12000 is returned as &quot;1.2e+4&quot;
    10000 is returned as &quot;1e+4&quot;
    </pre> </dd> 
<dt><b>bestr()</b></dt> 
<dd>Returns a string representing the number using engineering notation. For finite non-zero numbers, the absolute value of the significand is greater than or equal to 1 and less than 1000, and the exponent is a multiple of 3. The output corresponds to the output from &quot;<b>eparts()</b>&quot;.  <pre>      123 is returned as &quot;123e+0&quot;
     1230 is returned as &quot;1.23e+3&quot;
    12300 is returned as &quot;12.3e+3&quot;
    12000 is returned as &quot;12e+3&quot;
    10000 is returned as &quot;10e+3&quot;
    </pre> </dd> 
<dt><b>bdstr()</b></dt> 
<dd>Returns a string representing the number using decimal notation. The output corresponds to the output from &quot;<b>dparts()</b>&quot;.  <pre>      123 is returned as &quot;123&quot;
     1230 is returned as &quot;1230&quot;
    12300 is returned as &quot;12300&quot;
    12000 is returned as &quot;12000&quot;
    10000 is returned as &quot;10000&quot;
    </pre> </dd> 
<dt><b>bfstr()</b></dt> 
<dd>Returns a string representing the number using fractional notation. The output corresponds to the output from &quot;<b>fparts()</b>&quot;.  <pre>        12.345 is returned as &quot;2469/200&quot;
       123.45 is returned as &quot;2469/20&quot;
      1234.5 is returned as &quot;2469/2&quot;
     12345 is returned as &quot;12345&quot;
    123450 is returned as &quot;123450&quot;
    </pre> </dd> 
<dt><b>to_hex()</b></dt> 
<dd> <pre>    $x-&gt;to_hex();
    </pre> <p>Returns a hexadecimal string representation of the number. See also &quot;<b>from_hex()</b>&quot;.</p> </dd> 
<dt><b>to_oct()</b></dt> 
<dd> <pre>    $x-&gt;to_oct();
    </pre> <p>Returns an octal string representation of the number. See also &quot;<b>from_oct()</b>&quot;.</p> </dd> 
<dt><b>to_bin()</b></dt> 
<dd> <pre>    $x-&gt;to_bin();
    </pre> <p>Returns a binary string representation of the number. See also &quot;<b>from_bin()</b>&quot;.</p> </dd> 
<dt><b>to_bytes()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;new(&quot;1667327589&quot;);
    $s = $x-&gt;to_bytes();                    # $s = &quot;cafe&quot;
    </pre> <p>Returns a byte string representation of the number using big endian byte order. The invocand must be a non-negative, finite integer. See also &quot;<b>from_bytes()</b>&quot;.</p> </dd> 
<dt><b>to_ieee754()</b></dt> 
<dd>See &quot;<b>to_ieee754()</b>&quot; in Math::BigFloat.</dd> 
<dt><b>to_base()</b></dt> 
<dd> <pre>    $x = Math::BigInt-&gt;new(&quot;250&quot;);
    $x-&gt;to_base(2);     # returns &quot;11111010&quot;
    $x-&gt;to_base(8);     # returns &quot;372&quot;
    $x-&gt;to_base(16);    # returns &quot;fa&quot;
    </pre> <p>Returns a string representation of the number in the given base. If a collation sequence is given, the collation sequence determines which characters are used in the output.</p> <p>Here are some more examples</p>  <pre>    $x = Math::BigInt-&gt;new(&quot;16&quot;)-&gt;to_base(3);       # returns &quot;121&quot;
    $x = Math::BigInt-&gt;new(&quot;44027&quot;)-&gt;to_base(36);   # returns &quot;XYZ&quot;
    $x = Math::BigInt-&gt;new(&quot;58314&quot;)-&gt;to_base(42);   # returns &quot;Why&quot;
    $x = Math::BigInt-&gt;new(&quot;4&quot;)-&gt;to_base(2, &quot;-|&quot;);  # returns &quot;|--&quot;
    </pre> <p>If the collation sequence are the bytes from &quot;\x00&quot; to &quot;\xff&quot;, and the base is 256, then &quot;<b>to_base()</b>&quot; returns the same output as &quot;<b>to_bytes()</b>&quot;. In the following example, $x and $y are identical:</p>  <pre>    $cs = join &quot;&quot;, map chr, 0 .. 255;  # collation sequence
    $x = Math::BigInt -&gt; to_base(&quot;1230129310&quot;, 256, $cs)
    $y = Math::BigInt -&gt; to_bytes(&quot;1230129310&quot;);
    </pre> <p>See &quot;<b>from_base()</b>&quot; for information and examples.</p> </dd> 
<dt><b>to_base_num()</b></dt> 
<dd>Converts the given number to the given base. This method is equivalent to &quot;<b>to_base()</b>&quot;, but returns numbers in an array rather than characters in a string. In the output, the first element is the most significant.  <pre>    $x = Math::BigInt-&gt;new(13);         # decimal 13 is binary 1101
    $x-&gt;to_base_num(2);                 # returns [1, 1, 0, 1]
    $x = Math::BigInt-&gt;new(65191);
    $x-&gt;to_base_num(128);               # returns [3, 125, 39]
    </pre> </dd> 
<dt><b>as_hex()</b></dt> 
<dd> <pre>    $x-&gt;as_hex();
    </pre> <p>As, &quot;<b>to_hex()</b>&quot;, but with a &quot;0x&quot; prefix.</p> </dd> 
<dt><b>as_oct()</b></dt> 
<dd> <pre>    $x-&gt;as_oct();
    </pre> <p>As, &quot;<b>to_oct()</b>&quot;, but with a &quot;0&quot; prefix.</p> </dd> 
<dt><b>as_bin()</b></dt> 
<dd> <pre>    $x-&gt;as_bin();
    </pre> <p>As, &quot;<b>to_bin()</b>&quot;, but with a &quot;0b&quot; prefix.</p> </dd> 
<dt><b>as_bytes()</b></dt> 
<dd>This is an alias for &quot;<b>to_bytes()</b>&quot;.</dd>
</dl> <h3>Other conversion methods</h3>
<dl> 
<dt><b>numify()</b></dt> 
<dd> <pre>    print $x-&gt;numify();
    </pre> <p>Returns a Perl scalar from $x. It is used automatically whenever a scalar is needed, for instance in array index operations.</p> </dd>
</dl> <h3>Utility methods</h3>
<p>These utility methods are made public</p>
<dl> 
<dt><b>dec_str_to_dec_flt_str()</b></dt> 
<dd>Takes a string representing any valid number using decimal notation and converts it to a string representing the same number using decimal floating point notation. The output consists of five parts joined together: the sign of the significand, the absolute value of the significand as the smallest possible integer, the letter &quot;e&quot;, the sign of the exponent, and the absolute value of the exponent. If the input is invalid, nothing is returned.  <pre>    $str2 = $class -&gt; dec_str_to_dec_flt_str($str1);
    </pre> <p>Some examples</p>  <pre>    Input           Output
    31400.00e-4     +314e-2
    -0.00012300e8   -123e+2
    0               +0e+0
    </pre> </dd> 
<dt><b>hex_str_to_dec_flt_str()</b></dt> 
<dd>Takes a string representing any valid number using hexadecimal notation and converts it to a string representing the same number using decimal floating point notation. The output has the same format as that of &quot;<b>dec_str_to_dec_flt_str()</b>&quot;.  <pre>    $str2 = $class -&gt; hex_str_to_dec_flt_str($str1);
    </pre> <p>Some examples</p>  <pre>    Input           Output
    0xff            +255e+0
    </pre> <p>Some examples</p> </dd> 
<dt><b>oct_str_to_dec_flt_str()</b></dt> 
<dd>Takes a string representing any valid number using octal notation and converts it to a string representing the same number using decimal floating point notation. The output has the same format as that of &quot;<b>dec_str_to_dec_flt_str()</b>&quot;.  <pre>    $str2 = $class -&gt; oct_str_to_dec_flt_str($str1);
    </pre> </dd> 
<dt><b>bin_str_to_dec_flt_str()</b></dt> 
<dd>Takes a string representing any valid number using binary notation and converts it to a string representing the same number using decimal floating point notation. The output has the same format as that of &quot;<b>dec_str_to_dec_flt_str()</b>&quot;.  <pre>    $str2 = $class -&gt; bin_str_to_dec_flt_str($str1);
    </pre> </dd> 
<dt><b>dec_str_to_dec_str()</b></dt> 
<dd>Takes a string representing any valid number using decimal notation and converts it to a string representing the same number using decimal notation. If the number represents an integer, the output consists of a sign and the absolute value. If the number represents a non-integer, the output consists of a sign, the integer part of the number, the decimal point &quot;.&quot;, and the fraction part of the number without any trailing zeros. If the input is invalid, nothing is returned.</dd> 
<dt><b>hex_str_to_dec_str()</b></dt> 
<dd>Takes a string representing any valid number using hexadecimal notation and converts it to a string representing the same number using decimal notation. The output has the same format as that of &quot;<b>dec_str_to_dec_str()</b>&quot;.</dd> 
<dt><b>oct_str_to_dec_str()</b></dt> 
<dd>Takes a string representing any valid number using octal notation and converts it to a string representing the same number using decimal notation. The output has the same format as that of &quot;<b>dec_str_to_dec_str()</b>&quot;.</dd> 
<dt><b>bin_str_to_dec_str()</b></dt> 
<dd>Takes a string representing any valid number using binary notation and converts it to a string representing the same number using decimal notation. The output has the same format as that of &quot;<b>dec_str_to_dec_str()</b>&quot;.</dd>
</dl> <h2>ACCURACY AND PRECISION</h2>
<p>Math::BigInt and Math::BigFloat have full support for accuracy and precision based rounding, both automatically after every operation, as well as manually.</p>
<p>This section describes the accuracy/precision handling in Math::BigInt and Math::BigFloat as it used to be and as it is now, complete with an explanation of all terms and abbreviations.</p>
<p>Not yet implemented things (but with correct description) are marked with '!', things that need to be answered are marked with '?'.</p>
<p>In the next paragraph follows a short description of terms used here (because these may differ from terms used by others people or documentation).</p>
<p>During the rest of this document, the shortcuts A (for accuracy), P (for precision), R (rounding mode), and F (fallback) are be used.</p> <h3>Accuracy A</h3>
<p>Number of significant digits. Leading zeros are not counted. A number may have an accuracy greater than the non-zero digits when there are zeros in it or trailing zeros. For example, 123.456 has A of 6, 10203 has 5, 123.0506 has 7, 123.45000 has 8 and 0.000123 has 3.</p>
<p>The string output (of floating point numbers) is padded with zeros:</p>

<pre>    Initial value    P      A       Result          String
    ------------------------------------------------------------
    1234.01                 3       1230            1230
    1234.01                 6       1234.01         1234.01
    1234.1                  8       1234.1          1234.1000
</pre>
<p>For Math::BigInt objects, no padding occurs.</p> <h3>Precision P</h3>
<p>Precision is a fixed number of digits before (positive) or after (negative) the decimal point. For example, 123.45 has a precision of -2. 0 means an integer like 123 (or 120). A precision of 2 means at least two digits to the left of the decimal point are zero, so 123 with P = 1 becomes 120. Note that numbers with zeros before the decimal point may have different precisions, because 1200 can have P = 0, 1 or 2 (depending on what the initial value was). It could also have p &lt; 0, when the digits after the decimal point are zero.</p>
<p>The string output (of floating point numbers) is padded with zeros:</p>

<pre>    Initial value    P      A       Result          String
    ------------------------------------------------------------
    1234.01         -3              1000            1000
    1234            -2              1200            1200
    1234.5          -1              1230            1230
    1234.001         1              1234            1234.0
    1234.01          0              1234            1234
    1234.01          2              1234.01         1234.01
    1234.01          5              1234.01         1234.01000
</pre>
<p>For Math::BigInt objects, no padding occurs.</p> <h3>Rounding mode R</h3>
<p>When rounding a number, different 'styles' or 'kinds' of rounding are possible. (Note that random rounding, as in Math::Round, is not implemented.)</p>
<p><i>Directed rounding</i></p>
<p>These round modes always round in the same direction.</p>
<dl> 
<dt>'trunc'</dt> 
<dd>Round towards zero. Remove all digits following the rounding place, i.e., replace them with zeros. Thus, 987.65 rounded to tens (P=1) becomes 980, and rounded to the fourth significant digit becomes 987.6 (A=4). 123.456 rounded to the second place after the decimal point (P=-2) becomes 123.46. This corresponds to the IEEE 754 rounding mode 'roundTowardZero'.</dd>
</dl>
<p><i>Rounding to nearest</i></p>
<p>These rounding modes round to the nearest digit. They differ in how they determine which way to round in the ambiguous case when there is a tie.</p>
<dl> 
<dt>'even'</dt> 
<dd>Round towards the nearest even digit, e.g., when rounding to nearest integer, -5.5 becomes -6, 4.5 becomes 4, but 4.501 becomes 5. This corresponds to the IEEE 754 rounding mode 'roundTiesToEven'.</dd> 
<dt>'odd'</dt> 
<dd>Round towards the nearest odd digit, e.g., when rounding to nearest integer, 4.5 becomes 5, -5.5 becomes -5, but 5.501 becomes 6. This corresponds to the IEEE 754 rounding mode 'roundTiesToOdd'.</dd> 
<dt>'+inf'</dt> 
<dd>Round towards plus infinity, i.e., always round up. E.g., when rounding to the nearest integer, 4.5 becomes 5, -5.5 becomes -5, and 4.501 also becomes 5. This corresponds to the IEEE 754 rounding mode 'roundTiesToPositive'.</dd> 
<dt>'-inf'</dt> 
<dd>Round towards minus infinity, i.e., always round down. E.g., when rounding to the nearest integer, 4.5 becomes 4, -5.5 becomes -6, but 4.501 becomes 5. This corresponds to the IEEE 754 rounding mode 'roundTiesToNegative'.</dd> 
<dt>'zero'</dt> 
<dd>Round towards zero, i.e., round positive numbers down and negative numbers up. E.g., when rounding to the nearest integer, 4.5 becomes 4, -5.5 becomes -5, but 4.501 becomes 5. This corresponds to the IEEE 754 rounding mode 'roundTiesToZero'.</dd> 
<dt>'common'</dt> 
<dd>Round away from zero, i.e., round to the number with the largest absolute value. E.g., when rounding to the nearest integer, -1.5 becomes -2, 1.5 becomes 2 and 1.49 becomes 1. This corresponds to the IEEE 754 rounding mode 'roundTiesToAway'.</dd>
</dl> <h3>Fallback F</h3>
<p>When neither A nor P are defined, the fallback accuracy is used when computing values that would potentially give an infinite number of digits, e.g., division, roots, logarithms, trigonometric functions etc.</p> <h3>More details on rounding</h3>
<p>The handling of A &amp; P in MBI/MBF (the old core code shipped with Perl versions &lt;= 5.7.2) is like this:</p>
<dl> 
<dt>Precision</dt> 
<dd> <pre>  * bfround($p) is able to round to $p number of digits after the decimal
    point
  * otherwise P is unused
    </pre> </dd> 
<dt>Accuracy (significant digits)</dt> 
<dd> <pre>  * bround($a) rounds to $a significant digits
  * only bdiv() and bsqrt() take A as (optional) parameter
    + other operations simply create the same number (bneg etc), or
      more (bmul) of digits
    + rounding/truncating is only done when explicitly calling one
      of bround or bfround, and never for Math::BigInt (not implemented)
  * bsqrt() simply hands its accuracy argument over to bdiv.
  * the documentation and the comment in the code indicate two
    different ways on how bdiv() determines the maximum number
    of digits it should calculate, and the actual code does yet
    another thing
    POD:
      max($Math::BigFloat::div_scale,length(dividend)+length(divisor))
    Comment:
      result has at most max(scale, length(dividend), length(divisor)) digits
    Actual code:
      scale = max(scale, length(dividend)-1,length(divisor)-1);
      scale += length(divisor) - length(dividend);
    So for lx = 3, ly = 9, scale = 10, scale will actually be 16 (10
    So for lx = 3, ly = 9, scale = 10, scale will actually be 16
    (10+9-3). Actually, the 'difference' added to the scale is cal-
    culated from the number of &quot;significant digits&quot; in dividend and
    divisor, which is derived by looking at the length of the man-
    tissa. Which is wrong, since it includes the + sign (oops) and
    actually gets 2 for '+100' and 4 for '+101'. Oops again. Thus
    124/3 with div_scale=1 will get you '41.3' based on the strange
    assumption that 124 has 3 significant digits, while 120/7 will
    get you '17', not '17.1' since 120 is thought to have 2 signif-
    icant digits. The rounding after the division then uses the
    remainder and $y to determine whether it must round up or down.
 ?  I have no idea which is the right way. That's why I used a slightly more
 ?  simple scheme and tweaked the few failing testcases to match it.
    </pre> </dd>
</dl>
<p>This is how it works now:</p>
<dl> 
<dt>Setting/Accessing</dt> 
<dd> <pre>  * You can set the A global via Math::BigInt-&gt;accuracy() or
    Math::BigFloat-&gt;accuracy() or whatever class you are using.
  * You can also set P globally by using Math::SomeClass-&gt;precision()
    likewise.
  * Globals are classwide, and not inherited by subclasses.
  * to undefine A, use Math::SomeClass-&gt;accuracy(undef);
  * to undefine P, use Math::SomeClass-&gt;precision(undef);
  * Setting Math::SomeClass-&gt;accuracy() clears automatically
    Math::SomeClass-&gt;precision(), and vice versa.
  * To be valid, A must be &gt; 0, P can have any value.
  * If P is negative, this means round to the P'th place to the right of the
    decimal point; positive values mean to the left of the decimal point.
    P of 0 means round to integer.
  * to find out the current global A, use Math::SomeClass-&gt;accuracy()
  * to find out the current global P, use Math::SomeClass-&gt;precision()
  * use $x-&gt;accuracy() respective $x-&gt;precision() for the local
    setting of $x.
  * Please note that $x-&gt;accuracy() respective $x-&gt;precision()
    return eventually defined global A or P, when $x's A or P is not
    set.
    </pre> </dd> 
<dt>Creating numbers</dt> 
<dd> <pre>  * When you create a number, you can give the desired A or P via:
    $x = Math::BigInt-&gt;new($number,$A,$P);
  * Only one of A or P can be defined, otherwise the result is NaN
  * If no A or P is give ($x = Math::BigInt-&gt;new($number) form), then the
    globals (if set) will be used. Thus changing the global defaults later on
    will not change the A or P of previously created numbers (i.e., A and P of
    $x will be what was in effect when $x was created)
  * If given undef for A and P, NO rounding will occur, and the globals will
    NOT be used. This is used by subclasses to create numbers without
    suffering rounding in the parent. Thus a subclass is able to have its own
    globals enforced upon creation of a number by using
    $x = Math::BigInt-&gt;new($number,undef,undef):
        use Math::BigInt::SomeSubclass;
        use Math::BigInt;
        Math::BigInt-&gt;accuracy(2);
        Math::BigInt::SomeSubclass-&gt;accuracy(3);
        $x = Math::BigInt::SomeSubclass-&gt;new(1234);
    $x is now 1230, and not 1200. A subclass might choose to implement
    this otherwise, e.g. falling back to the parent's A and P.
    </pre> </dd> 
<dt>Usage</dt> 
<dd> <pre>  * If A or P are enabled/defined, they are used to round the result of each
    operation according to the rules below
  * Negative P is ignored in Math::BigInt, since Math::BigInt objects never
    have digits after the decimal point
  * Math::BigFloat uses Math::BigInt internally, but setting A or P inside
    Math::BigInt as globals does not tamper with the parts of a Math::BigFloat.
    A flag is used to mark all Math::BigFloat numbers as 'never round'.
    </pre> </dd> 
<dt>Precedence</dt> 
<dd> <pre>  * It only makes sense that a number has only one of A or P at a time.
    If you set either A or P on one object, or globally, the other one will
    be automatically cleared.
  * If two objects are involved in an operation, and one of them has A in
    effect, and the other P, this results in an error (NaN).
  * A takes precedence over P (Hint: A comes before P).
    If neither of them is defined, nothing is used, i.e. the result will have
    as many digits as it can (with an exception for bdiv/bsqrt) and will not
    be rounded.
  * There is another setting for bdiv() (and thus for bsqrt()). If neither of
    A or P is defined, bdiv() will use a fallback (F) of $div_scale digits.
    If either the dividend's or the divisor's mantissa has more digits than
    the value of F, the higher value will be used instead of F.
    This is to limit the digits (A) of the result (just consider what would
    happen with unlimited A and P in the case of 1/3 :-)
  * bdiv will calculate (at least) 4 more digits than required (determined by
    A, P or F), and, if F is not used, round the result
    (this will still fail in the case of a result like 0.12345000000001 with A
    or P of 5, but this can not be helped - or can it?)
  * Thus you can have the math done by on Math::Big* class in two modi:
    + never round (this is the default):
      This is done by setting A and P to undef. No math operation
      will round the result, with bdiv() and bsqrt() as exceptions to guard
      against overflows. You must explicitly call bround(), bfround() or
      round() (the latter with parameters).
      Note: Once you have rounded a number, the settings will 'stick' on it
      and 'infect' all other numbers engaged in math operations with it, since
      local settings have the highest precedence. So, to get SaferRound[tm],
      use a copy() before rounding like this:
        $x = Math::BigFloat-&gt;new(12.34);
        $y = Math::BigFloat-&gt;new(98.76);
        $z = $x * $y;                           # 1218.6984
        print $x-&gt;copy()-&gt;bround(3);            # 12.3 (but A is now 3!)
        $z = $x * $y;                           # still 1218.6984, without
                                                # copy would have been 1210!
    + round after each op:
      After each single operation (except for testing like is_zero()), the
      method round() is called and the result is rounded appropriately. By
      setting proper values for A and P, you can have all-the-same-A or
      all-the-same-P modes. For example, Math::Currency might set A to undef,
      and P to -2, globally.
 ?Maybe an extra option that forbids local A &amp; P settings would be in order,
 ?so that intermediate rounding does not 'poison' further math?
    </pre> </dd> 
<dt>Overriding globals</dt> 
<dd> <pre>  * you will be able to give A, P and R as an argument to all the calculation
    routines; the second parameter is A, the third one is P, and the fourth is
    R (shift right by one for binary operations like badd). P is used only if
    the first parameter (A) is undefined. These three parameters override the
    globals in the order detailed as follows, i.e. the first defined value
    wins:
    (local: per object, global: global default, parameter: argument to sub)
      + parameter A
      + parameter P
      + local A (if defined on both of the operands: smaller one is taken)
      + local P (if defined on both of the operands: bigger one is taken)
      + global A
      + global P
      + global F
  * bsqrt() will hand its arguments to bdiv(), as it used to, only now for two
    arguments (A and P) instead of one
    </pre> </dd> 
<dt>Local settings</dt> 
<dd> <pre>  * You can set A or P locally by using $x-&gt;accuracy() or
    $x-&gt;precision()
    and thus force different A and P for different objects/numbers.
  * Setting A or P this way immediately rounds $x to the new value.
  * $x-&gt;accuracy() clears $x-&gt;precision(), and vice versa.
    </pre> </dd> 
<dt>Rounding</dt> 
<dd> <pre>  * the rounding routines will use the respective global or local settings.
    bround() is for accuracy rounding, while bfround() is for precision
  * the two rounding functions take as the second parameter one of the
    following rounding modes (R):
    'even', 'odd', '+inf', '-inf', 'zero', 'trunc', 'common'
  * you can set/get the global R by using Math::SomeClass-&gt;round_mode()
    or by setting $Math::SomeClass::round_mode
  * after each operation, $result-&gt;round() is called, and the result may
    eventually be rounded (that is, if A or P were set either locally,
    globally or as parameter to the operation)
  * to manually round a number, call $x-&gt;round($A,$P,$round_mode);
    this will round the number by using the appropriate rounding function
    and then normalize it.
  * rounding modifies the local settings of the number:
        $x = Math::BigFloat-&gt;new(123.456);
        $x-&gt;accuracy(5);
        $x-&gt;bround(4);
    Here 4 takes precedence over 5, so 123.5 is the result and $x-&gt;accuracy()
    will be 4 from now on.
    </pre> </dd> 
<dt>Default values</dt> 
<dd> <pre>  * A: undef
  * P: undef
  * R: 'even'
  * F: 40
    </pre> </dd> 
<dt>Remarks</dt> 
<dd> <pre>  * The defaults are set up so that the new code gives the same results as
    the old code (except in a few cases on bdiv):
    + Both A and P are undefined and thus will not be used for rounding
      after each operation.
    + round() is thus a no-op, unless given extra parameters A and P
    </pre> </dd>
</dl> <h2>INTERNALS</h2>
<p>You should neither care about nor depend on the internal representation; it might change without notice. Use <b>ONLY</b> method calls like &quot;$x-&gt;sign();&quot; instead relying on the internal representation.</p> <h3>Math Library</h3>
<p>The mathematical computations are performed by a backend library. It is not required to specify which backend library to use, but some backend libraries are much faster than the default library.</p>
<p><i>The default library</i></p>
<p>The default library is Math::BigInt::Calc, which is implemented in pure Perl and hence does not require a compiler.</p>
<p><i>Specifying a library</i></p>
<p>The simple case</p>

<pre>    use Math::BigInt;
</pre>
<p>is equivalent to saying</p>

<pre>    use Math::BigInt try =&gt; 'Calc';
</pre>
<p>You can use a different backend library with, e.g.,</p>

<pre>    use Math::BigInt try =&gt; 'GMP';
</pre>
<p>which attempts to load the Math::BigInt::GMP library, and falls back to the default library if the specified library can't be loaded.</p>
<p>Multiple libraries can be specified by separating them by a comma, e.g.,</p>

<pre>    use Math::BigInt try =&gt; 'GMP,Pari';
</pre>
<p>If you request a specific set of libraries and do not allow fallback to the default library, specify them using &quot;only&quot;,</p>

<pre>    use Math::BigInt only =&gt; 'GMP,Pari';
</pre>
<p>If you prefer a specific set of libraries, but want to see a warning if the fallback library is used, specify them using &quot;lib&quot;,</p>

<pre>    use Math::BigInt lib =&gt; 'GMP,Pari';
</pre>
<p>The following first tries to find Math::BigInt::Foo, then Math::BigInt::Bar, and if this also fails, reverts to Math::BigInt::Calc:</p>

<pre>    use Math::BigInt try =&gt; 'Foo,Math::BigInt::Bar';
</pre>
<p><i>Which library to use?</i></p>
<p><b>Note</b>: General purpose packages should not be explicit about the library to use; let the script author decide which is best.</p>
<p>Math::BigInt::GMP, Math::BigInt::Pari, and Math::BigInt::GMPz are in cases involving big numbers much faster than Math::BigInt::Calc. However these libraries are slower when dealing with very small numbers (less than about 20 digits) and when converting very large numbers to decimal (for instance for printing, rounding, calculating their length in decimal etc.).</p>
<p>So please select carefully what library you want to use.</p>
<p>Different low-level libraries use different formats to store the numbers, so mixing them won't work. You should not depend on the number having a specific internal format.</p>
<p>See the respective math library module documentation for further details.</p>
<p><i>Loading multiple libraries</i></p>
<p>The first library that is successfully loaded is the one that will be used. Any further attempts at loading a different module will be ignored. This is to avoid the situation where module A requires math library X, and module B requires math library Y, causing modules A and B to be incompatible. For example,</p>

<pre>    use Math::BigInt;                   # loads default &quot;Calc&quot;
    use Math::BigFloat only =&gt; &quot;GMP&quot;;   # ignores &quot;GMP&quot;
</pre> <h3>Sign</h3>
<p>The sign is either '+', '-', 'NaN', '+inf' or '-inf'.</p>
<p>A sign of 'NaN' is used to represent values that are not numbers, e.g., the result of 0/0. '+inf' and '-inf' represen positive and negative infinity, respectively. For example you get '+inf' when dividing a positive number by 0, and '-inf' when dividing any negative number by 0.</p> <h2>EXAMPLES</h2>
<pre>  use Math::BigInt;
  sub bigint { Math::BigInt-&gt;new(shift); }
  $x = Math::BigInt-&gt;bstr(&quot;1234&quot;)       # string &quot;1234&quot;
  $x = &quot;$x&quot;;                            # same as bstr()
  $x = Math::BigInt-&gt;bneg(&quot;1234&quot;);      # Math::BigInt &quot;-1234&quot;
  $x = Math::BigInt-&gt;babs(&quot;-12345&quot;);    # Math::BigInt &quot;12345&quot;
  $x = Math::BigInt-&gt;bnorm(&quot;-0.00&quot;);    # Math::BigInt &quot;0&quot;
  $x = bigint(1) + bigint(2);           # Math::BigInt &quot;3&quot;
  $x = bigint(1) + &quot;2&quot;;                 # ditto (&quot;2&quot; becomes a Math::BigInt)
  $x = bigint(1);                       # Math::BigInt &quot;1&quot;
  $x = $x + 5 / 2;                      # Math::BigInt &quot;3&quot;
  $x = $x ** 3;                         # Math::BigInt &quot;27&quot;
  $x *= 2;                              # Math::BigInt &quot;54&quot;
  $x = Math::BigInt-&gt;new(0);            # Math::BigInt &quot;0&quot;
  $x--;                                 # Math::BigInt &quot;-1&quot;
  $x = Math::BigInt-&gt;badd(4,5)          # Math::BigInt &quot;9&quot;
  print $x-&gt;bsstr();                    # 9e+0
</pre>
<p>Examples for rounding:</p>

<pre>  use Math::BigFloat;
  use Test::More;
  $x = Math::BigFloat-&gt;new(123.4567);
  $y = Math::BigFloat-&gt;new(123.456789);
  Math::BigFloat-&gt;accuracy(4);          # no more A than 4
  is ($x-&gt;copy()-&gt;bround(),123.4);      # even rounding
  print $x-&gt;copy()-&gt;bround(),&quot;\n&quot;;      # 123.4
  Math::BigFloat-&gt;round_mode('odd');    # round to odd
  print $x-&gt;copy()-&gt;bround(),&quot;\n&quot;;      # 123.5
  Math::BigFloat-&gt;accuracy(5);          # no more A than 5
  Math::BigFloat-&gt;round_mode('odd');    # round to odd
  print $x-&gt;copy()-&gt;bround(),&quot;\n&quot;;      # 123.46
  $y = $x-&gt;copy()-&gt;bround(4),&quot;\n&quot;;      # A = 4: 123.4
  print &quot;$y, &quot;,$y-&gt;accuracy(),&quot;\n&quot;;     # 123.4, 4
  Math::BigFloat-&gt;accuracy(undef);      # A not important now
  Math::BigFloat-&gt;precision(2);         # P important
  print $x-&gt;copy()-&gt;bnorm(),&quot;\n&quot;;       # 123.46
  print $x-&gt;copy()-&gt;bround(),&quot;\n&quot;;      # 123.46
</pre>
<p>Examples for converting:</p>

<pre>  my $x = Math::BigInt-&gt;new('0b1'.'01' x 123);
  print &quot;bin: &quot;,$x-&gt;as_bin(),&quot; hex:&quot;,$x-&gt;as_hex(),&quot; dec: &quot;,$x,&quot;\n&quot;;
</pre> <h2>NUMERIC LITERALS</h2>
<p>After &quot;use Math::BigInt ':constant'&quot; all numeric literals in the given scope are converted to &quot;Math::BigInt&quot; objects. This conversion happens at compile time. Every non-integer is convert to a NaN.</p>
<p>For example,</p>

<pre>    perl -MMath::BigInt=:constant -le 'print 2**150'
</pre>
<p>prints the exact value of &quot;2**150&quot;. Note that without conversion of constants to objects the expression &quot;2**150&quot; is calculated using Perl scalars, which leads to an inaccurate result.</p>
<p>Please note that strings are not affected, so that</p>

<pre>    use Math::BigInt qw/:constant/;
    $x = &quot;1234567890123456789012345678901234567890&quot;
            + &quot;123456789123456789&quot;;
</pre>
<p>does give you what you expect. You need an explicit Math::BigInt-&gt;<b>new()</b> around at least one of the operands. You should also quote large constants to prevent loss of precision:</p>

<pre>    use Math::BigInt;
    $x = Math::BigInt-&gt;new(&quot;1234567889123456789123456789123456789&quot;);
</pre>
<p>Without the quotes Perl first converts the large number to a floating point constant at compile time, and then converts the result to a Math::BigInt object at run time, which results in an inaccurate result.</p> <h3>Hexadecimal, octal, and binary floating point literals</h3>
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
</pre> <h2>PERFORMANCE</h2>
<p>Using the form $x += $y; etc over $x = $x + $y is faster, since a copy of $x must be made in the second case. For long numbers, the copy can eat up to 20% of the work (in the case of addition/subtraction, less for multiplication/division). If $y is very small compared to $x, the form $x += $y is MUCH faster than $x = $x + $y since making the copy of $x takes more time then the actual addition.</p>
<p>With a technique called copy-on-write, the cost of copying with overload could be minimized or even completely avoided. A test implementation of COW did show performance gains for overloaded math, but introduced a performance loss due to a constant overhead for all other operations. So Math::BigInt does currently not COW.</p>
<p>The rewritten version of this module (vs. v0.01) is slower on certain operations, like &quot;<b>new()</b>&quot;, &quot;<b>bstr()</b>&quot; and &quot;<b>numify()</b>&quot;. The reason are that it does now more work and handles much more cases. The time spent in these operations is usually gained in the other math operations so that code on the average should get (much) faster. If they don't, please contact the author.</p>
<p>Some operations may be slower for small numbers, but are significantly faster for big numbers. Other operations are now constant (O(1), like &quot;<b>bneg()</b>&quot;, &quot;<b>babs()</b>&quot; etc), instead of O(N) and thus nearly always take much less time. These optimizations were done on purpose.</p>
<p>If you find the Calc module to slow, try to install any of the replacement modules and see if they help you.</p> <h3>Alternative math libraries</h3>
<p>You can use an alternative library to drive Math::BigInt. See the section &quot;Math Library&quot; for more information.</p>
<p>For more benchmark results see &lt;http://bloodgate.com/perl/benchmarks.html&gt;.</p> <h2>SUBCLASSING</h2> <h3>Subclassing Math::BigInt</h3>
<p>The basic design of Math::BigInt allows simple subclasses with very little work, as long as a few simple rules are followed:</p>
<ul> <li>The public API must remain consistent, i.e. if a sub-class is overloading addition, the sub-class must use the same name, in this case <b>badd()</b>. The reason for this is that Math::BigInt is optimized to call the object methods directly.</li> <li>The private object hash keys like &quot;$x-&gt;{sign}&quot; may not be changed, but additional keys can be added, like &quot;$x-&gt;{_custom}&quot;.</li> <li>Accessor functions are available for all existing object hash keys and should be used instead of directly accessing the internal hash keys. The reason for this is that Math::BigInt itself has a pluggable interface which permits it to support different storage methods.</li>
</ul>
<p>More complex sub-classes may have to replicate more of the logic internal of Math::BigInt if they need to change more basic behaviors. A subclass that needs to merely change the output only needs to overload &quot;<b>bstr()</b>&quot;.</p>
<p>All other object methods and overloaded functions can be directly inherited from the parent class.</p>
<p>At the very minimum, any subclass needs to provide its own &quot;<b>new()</b>&quot; and can store additional hash keys in the object. There are also some package globals that must be defined, e.g.:</p>

<pre>    # Globals
    our $accuracy = 2;          # round to 2 decimal places
    our $precision = undef;
    our $round_mode = 'even';
    our $div_scale = 40;
</pre>
<p>Additionally, you might want to provide the following two globals to allow auto-upgrading and auto-downgrading:</p>

<pre>    our $upgrade = undef;
    our $downgrade = undef;
</pre>
<p>This allows Math::BigInt to correctly retrieve package globals from the subclass, like $SubClass::precision. See &quot;t/Math/BigInt/Subclass.pm&quot;, &quot;t/Math/BigFloat/SubClass.pm&quot;, or &quot;t/Math/BigRat/SubClass.pm&quot; for subclass examples.</p>
<p>Don't forget to</p>

<pre>    use overload;
</pre>
<p>in your subclass to automatically inherit the overloading from the parent. If you like, you can change part of the overloading, look at Math::String for an example.</p> <h2>UPGRADING</h2>
<p>When used like this:</p>

<pre>    use Math::BigInt upgrade =&gt; 'Foo::Bar';
    use Math::BigInt;
    Math::BigInt -&gt; upgrade('Foo::Bar');
</pre>
<p>any operation whose result cannot be represented as an Math::BigInt object is upgraded to the class Foo::Bar. Usually this is used in conjunction with Math::BigRat or Math::BigFloat:</p>

<pre>    use Math::BigInt upgrade =&gt; 'Math::BigFloat';
</pre>
<p>For example, the following returns 3 as a Math::BigInt when no upgrading is defined, and 3.125 as a Math::BigFloat if Math::BigInt is set to upgrade to Math::BigFloat:</p>

<pre>    $x = Math::BigInt -&gt; new(25) -&gt; bdiv(8);
</pre>
<p>As a shortcut, you can use the module bignum:</p>

<pre>    use bignum;
</pre>
<p>which is also good for one-liners:</p>

<pre>    perl -Mbignum -le 'print 2 ** 255'
</pre>
<p>This makes it possible to mix arguments of different classes (as in 2.5 + 2) as well as preserve accuracy (as in <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)).</p> <h3>Auto-upgrade</h3>
<p>The following methods upgrade themselves unconditionally; that is if upgrade is in effect, they always hands up their work:</p>

<pre>    bdiv bfdiv btdiv bsqrt blog bexp bpi bsin bcos batan batan2
</pre>
<p>All other methods upgrade themselves only when one (or all) of their arguments are of the class mentioned in $upgrade.</p> <h2>EXPORTS</h2>
<p>&quot;Math::BigInt&quot; exports nothing by default, but can export the following methods:</p>

<pre>    bgcd
    blcm
</pre> <h2>CAVEATS</h2>
<p>Some things might not work as you expect them. Below is documented what is known to be troublesome:</p>
<dl> 
<dt>Comparing numbers as strings</dt> 
<dd>Both &quot;<b>bstr()</b>&quot; and &quot;<b>bsstr()</b>&quot; as well as stringify via overload drop the leading '+'. This is to be consistent with Perl and to make &quot;cmp&quot; (especially with overloading) to work as you expect. It also solves problems with &quot;Test.pm&quot; and Test::More, which stringify arguments before comparing them. <p>Mark Biggar said, when asked about to drop the '+' altogether, or make only &quot;cmp&quot; work:</p>  <pre>    I agree (with the first alternative), don't add the '+' on positive
    numbers.  It's not as important anymore with the new internal form
    for numbers.  It made doing things like abs and neg easier, but
    those have to be done differently now anyway.
    </pre> <p>So, the following examples now works as expected:</p>  <pre>    use Test::More tests =&gt; 1;
    use Math::BigInt;
    my $x = Math::BigInt -&gt; new(3*3);
    my $y = Math::BigInt -&gt; new(3*3);
    is($x,3*3, 'multiplication');
    print &quot;$x eq 9&quot; if $x eq $y;
    print &quot;$x eq 9&quot; if $x eq '9';
    print &quot;$x eq 9&quot; if $x eq 3*3;
    </pre> <p>Additionally, the following still works:</p>  <pre>    print &quot;$x == 9&quot; if $x == $y;
    print &quot;$x == 9&quot; if $x == 9;
    print &quot;$x == 9&quot; if $x == 3*3;
    </pre> <p>There is now a &quot;<b>bsstr()</b>&quot; method to get the string in scientific notation aka 1e+2 instead of 100. Be advised that overloaded 'eq' always uses <b>bstr()</b> for comparison, but Perl represents some numbers as 100 and others as 1e+308. If in doubt, convert both arguments to Math::BigInt before comparing them as strings:</p>  <pre>    use Test::More tests =&gt; 3;
    use Math::BigInt;
    $x = Math::BigInt-&gt;new('1e56');
    $y = 1e56;
    is($x,$y);                     # fails
    is($x-&gt;bsstr(), $y);           # okay
    $y = Math::BigInt-&gt;new($y);
    is($x, $y);                    # okay
    </pre> <p>Alternatively, simply use &quot;&lt;=&gt;&quot; for comparisons, this always gets it right. There is not yet a way to get a number automatically represented as a string that matches exactly the way Perl represents it.</p> </dd> 
<dt><b>oct()</b>/<b>hex()</b></dt> 
<dd>These perl routines currently (as of Perl v.5.8.6) cannot handle passed inf.  <pre>    te@linux:~&gt; perl -wle 'print 2 ** 3333'
    Inf
    te@linux:~&gt; perl -wle 'print 2 ** 3333 == 2 ** 3333'
    1
    te@linux:~&gt; perl -wle 'print oct(2 ** 3333)'
    0
    te@linux:~&gt; perl -wle 'print hex(2 ** 3333)'
    Illegal hexadecimal digit 'I' ignored at -e line 1.
    0
    </pre> <p>The same problems occur if you pass them Math::BigInt-&gt;<b>binf()</b> objects. Since overloading these routines is not possible, this cannot be fixed from Math::BigInt.</p> </dd> 
<dt><b>int()</b></dt> 
<dd>&quot;<b>int()</b>&quot; returns (at least for Perl v5.7.1 and up) another Math::BigInt, not a Perl scalar:  <pre>    $x = Math::BigInt-&gt;new(123);
    $y = int($x);                           # 123 as a Math::BigInt
    $x = Math::BigFloat-&gt;new(123.45);
    $y = int($x);                           # 123 as a Math::BigFloat
    </pre> <p>If you want a real Perl scalar, use &quot;<b>numify()</b>&quot;:</p>  <pre>    $y = $x-&gt;numify();                      # 123 as a scalar
    </pre> <p>This is seldom necessary, though, because this is done automatically, like when you access an array:</p>  <pre>    $z = $array[$x];                        # does work automatically
    </pre> </dd> 
<dt>Modifying and =</dt> 
<dd>Beware of:  <pre>    $x = Math::BigFloat-&gt;new(5);
    $y = $x;
    </pre> <p>This makes a second reference to the <b>same</b> object and stores it in $y. Thus anything that modifies $x (except overloaded operators) also modifies $y, and vice versa. Or in other words, &quot;=&quot; is only safe if you modify your Math::BigInt objects only via overloaded math. As soon as you use a method call it breaks:</p>  <pre>    $x-&gt;bmul(2);
    print &quot;$x, $y\n&quot;;       # prints '10, 10'
    </pre> <p>If you want a true copy of $x, use:</p>  <pre>    $y = $x-&gt;copy();
    </pre> <p>You can also chain the calls like this, this first makes a copy and then multiply it by 2:</p>  <pre>    $y = $x-&gt;copy()-&gt;bmul(2);
    </pre> <p>See also the documentation for overload.pm regarding &quot;=&quot;.</p> </dd> 
<dt>Overloading -$x</dt> 
<dd>The following:  <pre>    $x = -$x;
    </pre> <p>is slower than</p>  <pre>    $x-&gt;bneg();
    </pre> <p>since overload calls &quot;sub($x,0,1);&quot; instead of neg($x). The first variant needs to preserve $x since it does not know that it later gets overwritten. This makes a copy of $x and takes O(N), but $x-&gt;<b>bneg()</b> is O(1).</p> </dd> 
<dt>Mixing different object types</dt> 
<dd>With overloaded operators, it is the first (dominating) operand that determines which method is called. Here are some examples showing what actually gets called in various cases.  <pre>    use Math::BigInt;
    use Math::BigFloat;
    $mbf  = Math::BigFloat-&gt;new(5);
    $mbi2 = Math::BigInt-&gt;new(5);
    $mbi  = Math::BigInt-&gt;new(2);
                                    # what actually gets called:
    $float = $mbf + $mbi;           # $mbf-&gt;badd($mbi)
    $float = $mbf / $mbi;           # $mbf-&gt;bdiv($mbi)
    $integer = $mbi + $mbf;         # $mbi-&gt;badd($mbf)
    $integer = $mbi2 / $mbi;        # $mbi2-&gt;bdiv($mbi)
    $integer = $mbi2 / $mbf;        # $mbi2-&gt;bdiv($mbf)
    </pre> <p>For instance, Math::BigInt-&gt;<b>bdiv()</b> always returns a Math::BigInt, regardless of whether the second operant is a Math::BigFloat. To get a Math::BigFloat you either need to call the operation manually, make sure each operand already is a Math::BigFloat, or cast to that type via Math::BigFloat-&gt;<b>new()</b>:</p>  <pre>    $float = Math::BigFloat-&gt;new($mbi2) / $mbi;     # = 2.5
    </pre> <p>Beware of casting the entire expression, as this would cast the result, at which point it is too late:</p>  <pre>    $float = Math::BigFloat-&gt;new($mbi2 / $mbi);     # = 2
    </pre> <p>Beware also of the order of more complicated expressions like:</p>  <pre>    $integer = ($mbi2 + $mbi) / $mbf;               # int / float =&gt; int
    $integer = $mbi2 / Math::BigFloat-&gt;new($mbi);   # ditto
    </pre> <p>If in doubt, break the expression into simpler terms, or cast all operands to the desired resulting type.</p> <p>Scalar values are a bit different, since:</p>  <pre>    $float = 2 + $mbf;
    $float = $mbf + 2;
    </pre> <p>both result in the proper type due to the way the overloaded math works.</p> <p>This section also applies to other overloaded math packages, like Math::String.</p> <p>One solution to you problem might be autoupgrading|upgrading. See the pragmas bignum, bigint and bigrat for an easy way to do this.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-math-bigint at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=Math-BigInt&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Math::BigInt
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;https://github.com/pjacklam/p5-Math-BigInt&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=Math-BigInt&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Math-BigInt&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=Math-BigInt&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Math::BigFloat and Math::BigRat as well as the backend libraries Math::BigInt::FastCalc, Math::BigInt::GMP, and Math::BigInt::Pari, Math::BigInt::GMPz, and Math::BigInt::BitVect.</p>
<p>The pragmas bigint, bigfloat, and bigrat might also be of interest. In addition there is the bignum pragma which does upgrading and downgrading.</p> <h2>AUTHORS</h2>
<ul> <li>Mark Biggar, overloaded interface by Ilya Zakharevich, 1996-2001.</li> <li>Completely rewritten by Tels &lt;http://bloodgate.com&gt;, 2001-2008.</li> <li>Florian Ragwitz &lt;flora@cpan.org&gt;, 2010.</li> <li>Peter John Acklam &lt;pjacklam@gmail.com&gt;, 2011-.</li>
</ul>
<p>Many people contributed in one or more ways to the final beast, see the file CREDITS for an (incomplete) list. If you miss your name, please drop me a mail. Thank you!</p>
