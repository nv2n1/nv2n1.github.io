---
title: "bigint(3)"
name: "bigint"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigint/"
description: "bigint – transparent big integer support for Perl"
---

<p>bigint – transparent big integer support for Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use bigint;
    $x = 2 + 4.5;                       # Math::BigInt 6
    print 2 ** 512;                     # Math::BigInt 134...096
    print inf + 42;                     # Math::BigInt inf
    print NaN * 7;                      # Math::BigInt NaN
    print hex("0x1234567890123490");    # Perl v5.10.0 or later
    {
        no bigint;
        print 2 ** 256;                 # a normal Perl scalar now
    }
    # for older Perls, import into current package:
    use bigint qw/hex oct/;
    print hex("0x1234567890123490");
    print oct("01234567890123490");</code></pre><h2>DESCRIPTION</h2>
<p>All numeric literal in the given scope are converted to Math::BigInt objects. Numeric literal that represent non-integers are truncated to an integer. All results of expressions are also truncated to integer.</p>
<p>All operators (including basic math operations) except the range operator &quot;..&quot; are overloaded.</p>
<p>Unlike the integer pragma, the &quot;bigint&quot; pragma creates integers that are only limited in their size by the available memory.</p>
<p>So, the following:</p>

<pre>    use bigint;
    $x = 1234;
</pre>
<p>creates a Math::BigInt and stores a reference to in $x. This happens transparently and behind your back, so to speak.</p>
<p>You can see this with the following:</p>

<pre>    perl -Mbigint -le 'print ref(1234)'
</pre>
<p>Since numbers are actually objects, you can call all the usual methods from Math::BigFloat on them. This even works to some extent on expressions:</p>

<pre>    perl -Mbigint -le '$x = 1234; print $x-&gt;bdec()'
    perl -Mbigint -le 'print 1234-&gt;copy()-&gt;binc();'
    perl -Mbigint -le 'print 1234-&gt;copy()-&gt;binc-&gt;badd(6);'
    perl -Mbigint -le 'print +(1234)-&gt;copy()-&gt;binc()'
</pre>
<p>(Note that print doesn't do what you expect if the expression starts with '(' hence the &quot;+&quot;)</p>
<p>You can even chain the operations together as usual:</p>

<pre>    perl -Mbigint -le 'print 1234-&gt;copy()-&gt;binc-&gt;badd(6);'
    1241
</pre>
<p>Please note the following does not work as expected (prints nothing), since overloading of '..' is not yet possible in Perl (as of v5.8.0):</p>

<pre>    perl -Mbigint -le 'for (1..2) { print ref($_); }'
</pre> <h3>use integer vs. use bigint</h3>
<p>There are some difference between &quot;use integer&quot; and &quot;use bigint&quot;.</p>
<p>Whereas &quot;use integer&quot; is limited to what can be handled as a Perl scalar, &quot;use bigint&quot; can handle arbitrarily large integers.</p>
<p>Also, &quot;use integer&quot; does affect assignments to variables and the return value of some functions. &quot;use bigint&quot; truncates these results to integer:</p>

<pre>    # perl -Minteger -wle 'print 3.2'
    3.2
    # perl -Minteger -wle 'print 3.2 + 0'
    3
    # perl -Mbigint -wle 'print 3.2'
    3
    # perl -Mbigint -wle 'print 3.2 + 0'
    3
    # perl -Mbigint -wle 'print exp(1) + 0'
    2
    # perl -Mbigint -wle 'print exp(1)'
    2
    # perl -Minteger -wle 'print exp(1)'
    2.71828182845905
    # perl -Minteger -wle 'print exp(1) + 0'
    2
</pre>
<p>In practice this seldom makes a difference for small integers as <b>parts and</b> <b>results</b> of expressions are truncated anyway, but this can, for instance, affect the return value of subroutines:</p>

<pre>    sub three_integer { use integer; return 3.2; }
    sub three_bigint { use bigint; return 3.2; }
    print three_integer(), &quot; &quot;, three_bigint(),&quot;\n&quot;;    # prints &quot;3.2 3&quot;
</pre> <h3>Options</h3>
<p>&quot;bigint&quot; recognizes some options that can be passed while loading it via &quot;use&quot;. The following options exist:</p>
<dl> 
<dt>a or accuracy</dt> 
<dd>This sets the accuracy for all math operations. The argument must be greater than or equal to zero. See Math::BigInt's <b>bround()</b> method for details.  <pre>    perl -Mbigint=a,2 -le 'print 12345+1'
    </pre> <p>Note that setting precision and accuracy at the same time is not possible.</p> </dd> 
<dt>p or precision</dt> 
<dd>This sets the precision for all math operations. The argument can be any integer. Negative values mean a fixed number of digits after the dot, and are ignored since all operations happen in integer space. A positive value rounds to this digit left from the dot. 0 means round to integer. See Math::BigInt's <b>bfround()</b> method for details.  <pre>    perl -mbigint=p,5 -le 'print 123456789+123'
    </pre> <p>Note that setting precision and accuracy at the same time is not possible.</p> </dd> 
<dt>t or trace</dt> 
<dd>This enables a trace mode and is primarily for debugging.</dd> 
<dt>l, lib, try, or only</dt> 
<dd>Load a different math lib, see &quot;Math Library&quot;.  <pre>    perl -Mbigint=l,GMP -e 'print 2 ** 512'
    perl -Mbigint=lib,GMP -e 'print 2 ** 512'
    perl -Mbigint=try,GMP -e 'print 2 ** 512'
    perl -Mbigint=only,GMP -e 'print 2 ** 512'
    </pre> </dd> 
<dt>hex</dt> 
<dd>Override the built-in <b>hex()</b> method with a version that can handle big numbers. This overrides it by exporting it to the current package. Under Perl v5.10.0 and higher, this is not necessary, as <b>hex()</b> is lexically overridden in the current scope whenever the &quot;bigint&quot; pragma is active.</dd> 
<dt>oct</dt> 
<dd>Override the built-in <b>oct()</b> method with a version that can handle big numbers. This overrides it by exporting it to the current package. Under Perl v5.10.0 and higher, this is not so necessary, as <b>oct()</b> is lexically overridden in the current scope whenever the &quot;bigint&quot; pragma is active.</dd> 
<dt>v or version</dt> 
<dd>this prints out the name and version of the modules and then exits.  <pre>    perl -Mbigint=v
    </pre> </dd>
</dl> <h3>Math Library</h3>
<p>Math with the numbers is done (by default) by a backend library module called Math::BigInt::Calc. The default is equivalent to saying:</p>

<pre>    use bigint lib =&gt; 'Calc';
</pre>
<p>you can change this by using:</p>

<pre>    use bigint lib =&gt; 'GMP';
</pre>
<p>The following would first try to find Math::BigInt::Foo, then Math::BigInt::Bar, and if this also fails, revert to Math::BigInt::Calc:</p>

<pre>    use bigint lib =&gt; 'Foo,Math::BigInt::Bar';
</pre>
<p>Using c&lt;lib&gt; warns if none of the specified libraries can be found and Math::BigInt fell back to one of the default libraries. To suppress this warning, use c&lt;try&gt; instead:</p>

<pre>    use bigint try =&gt; 'GMP';
</pre>
<p>If you want the code to die instead of falling back, use &quot;only&quot; instead:</p>

<pre>    use bigint only =&gt; 'GMP';
</pre>
<p>Please see the respective module documentation for further details.</p> <h3>Method calls</h3>
<p>Since all numbers are now objects, you can use all methods that are part of the Math::BigInt API.</p>
<p>But a warning is in order. When using the following to make a copy of a number, only a shallow copy will be made.</p>

<pre>    $x = 9; $y = $x;
    $x = $y = 7;
</pre>
<p>Using the copy or the original with overloaded math is okay, e.g., the following work:</p>

<pre>    $x = 9; $y = $x;
    print $x + 1, &quot; &quot;, $y,&quot;\n&quot;;     # prints 10 9
</pre>
<p>but calling any method that modifies the number directly will result in <b>both</b> the original and the copy being destroyed:</p>

<pre>    $x = 9; $y = $x;
    print $x-&gt;badd(1), &quot; &quot;, $y,&quot;\n&quot;;        # prints 10 10
    $x = 9; $y = $x;
    print $x-&gt;binc(1), &quot; &quot;, $y,&quot;\n&quot;;        # prints 10 10
    $x = 9; $y = $x;
    print $x-&gt;bmul(2), &quot; &quot;, $y,&quot;\n&quot;;        # prints 18 18
</pre>
<p>Using methods that do not modify, but test that the contents works:</p>

<pre>    $x = 9; $y = $x;
    $z = 9 if $x-&gt;is_zero();                # works fine
</pre>
<p>See the documentation about the copy constructor and &quot;=&quot; in overload, as well as the documentation in Math::BigInt for further details.</p> <h3>Methods</h3>
<dl> 
<dt><b>inf()</b></dt> 
<dd>A shortcut to return Math::BigInt-&gt;<b>binf()</b>. Useful because Perl does not always handle bareword &quot;inf&quot; properly.</dd> 
<dt><b>NaN()</b></dt> 
<dd>A shortcut to return Math::BigInt-&gt;<b>bnan()</b>. Useful because Perl does not always handle bareword &quot;NaN&quot; properly.</dd> 
<dt>e</dt> 
<dd> <pre>    # perl -Mbigint=e -wle 'print e'
    </pre> <p>Returns Euler's number &quot;e&quot;, aka <b>exp</b>(1). Note that under &quot;bigint&quot;, this is truncated to an integer, i.e., 2.</p> </dd> 
<dt>PI</dt> 
<dd> <pre>    # perl -Mbigint=PI -wle 'print PI'
    </pre> <p>Returns PI. Note that under &quot;bigint&quot;, this is truncated to an integer, i.e., 3.</p> </dd> 
<dt><b>bexp()</b></dt> 
<dd> <pre>    bexp($power, $accuracy);
    </pre> <p>Returns Euler's number &quot;e&quot; raised to the appropriate power, to the wanted accuracy.</p> <p>Note that under &quot;bigint&quot;, the result is truncated to an integer.</p> <p>Example:</p>  <pre>    # perl -Mbigint=bexp -wle 'print bexp(1,80)'
    </pre> </dd> 
<dt><b>bpi()</b></dt> 
<dd> <pre>    bpi($accuracy);
    </pre> <p>Returns PI to the wanted accuracy. Note that under &quot;bigint&quot;, this is truncated to an integer, i.e., 3.</p> <p>Example:</p>  <pre>    # perl -Mbigint=bpi -wle 'print bpi(80)'
    </pre> </dd> 
<dt><b>accuracy()</b></dt> 
<dd>Set or get the accuracy.</dd> 
<dt><b>precision()</b></dt> 
<dd>Set or get the precision.</dd> 
<dt><b>round_mode()</b></dt> 
<dd>Set or get the rounding mode.</dd> 
<dt><b>div_scale()</b></dt> 
<dd>Set or get the division scale.</dd> 
<dt><b>in_effect()</b></dt> 
<dd> <pre>    use bigint;
    print &quot;in effect\n&quot; if bigint::in_effect;       # true
    {
        no bigint;
        print &quot;in effect\n&quot; if bigint::in_effect;   # false
    }
    </pre> <p>Returns true or false if &quot;bigint&quot; is in effect in the current scope.</p> <p>This method only works on Perl v5.9.4 or later.</p> </dd>
</dl> <h2>CAVEATS</h2>
<dl> 
<dt>Hexadecimal, octal, and binary floating point literals</dt> 
<dd>Perl (and this module) accepts hexadecimal, octal, and binary floating point literals, but use them with care with Perl versions before v5.32.0, because some versions of Perl silently give the wrong result.</dd> 
<dt>Operator vs literal overloading</dt> 
<dd>&quot;bigint&quot; works by overloading handling of integer and floating point literals, converting them to Math::BigInt objects. <p>This means that arithmetic involving only string values or string literals are performed using Perl's built-in operators.</p> <p>For example:</p>  <pre>    use bigint;
    my $x = &quot;900000000000000009&quot;;
    my $y = &quot;900000000000000007&quot;;
    print $x - $y;
    </pre> <p>outputs 0 on default 32-bit builds, since &quot;bigint&quot; never sees the string literals. To ensure the expression is all treated as &quot;Math::BigInt&quot; objects, use a literal number in the expression:</p>  <pre>    print +(0+$x) - $y;
    </pre> </dd> 
<dt>Ranges</dt> 
<dd>Perl does not allow overloading of ranges, so you can neither safely use ranges with &quot;bigint&quot; endpoints, nor is the iterator variable a &quot;Math::BigInt&quot;.  <pre>    use 5.010;
    for my $i (12..13) {
      for my $j (20..21) {
        say $i ** $j;  # produces a floating-point number,
                       # not an object
      }
    }
    </pre> </dd> 
<dt><b>in_effect()</b></dt> 
<dd>This method only works on Perl v5.9.4 or later.</dd> 
<dt><b>hex()</b>/<b>oct()</b></dt> 
<dd>&quot;bigint&quot; overrides these routines with versions that can also handle big integer values. Under Perl prior to version v5.9.4, however, this will not happen unless you specifically ask for it with the two import tags &quot;hex&quot; and &quot;oct&quot; - and then it will be global and cannot be disabled inside a scope with &quot;no bigint&quot;:  <pre>    use bigint qw/hex oct/;
    print hex(&quot;0x1234567890123456&quot;);
    {
        no bigint;
        print hex(&quot;0x1234567890123456&quot;);
    }
    </pre> <p>The second call to <b>hex()</b> will warn about a non-portable constant.</p> <p>Compare this to:</p>  <pre>    use bigint;
    # will warn only under Perl older than v5.9.4
    print hex(&quot;0x1234567890123456&quot;);
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Some cool command line examples to impress the Python crowd ;) You might want to compare them to the results under -Mbigfloat or -Mbigrat:</p>

<pre>    perl -Mbigint -le 'print sqrt(33)'
    perl -Mbigint -le 'print 2**255'
    perl -Mbigint -le 'print 4.5+2**255'
    perl -Mbigint -le 'print 123-&gt;is_odd()'
    perl -Mbigint=l,GMP -le 'print 7 ** 7777'
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-bignum at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=bignum&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc bigint
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;https://github.com/pjacklam/p5-bignum&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=bignum&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/bignum&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=bignum&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>bignum and bigrat.</p>
<p>Math::BigInt, Math::BigFloat, Math::BigRat and Math::Big as well as Math::BigInt::FastCalc, Math::BigInt::Pari and Math::BigInt::GMP.</p> <h2>AUTHORS</h2>
<ul> <li>(C) by Tels &lt;http://bloodgate.com/&gt; in early 2002 - 2007.</li> <li>Maintained by Peter John Acklam &lt;pjacklam@gmail.com&gt;, 2014-.</li>
</ul>
