---
title: "bignum(3)"
name: "bignum"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bignum/"
description: "bignum – transparent big number support for Perl"
---

<p>bignum – transparent big number support for Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use bignum;
    $x = 2 + 4.5;                       # Math::BigFloat 6.5
    print 2 ** 512 * 0.1;               # Math::BigFloat 134...09.6
    print 2 ** 512;                     # Math::BigInt 134...096
    print inf + 42;                     # Math::BigInt inf
    print NaN * 7;                      # Math::BigInt NaN
    print hex("0x1234567890123490");    # Perl v5.10.0 or later
    {
        no bignum;
        print 2 ** 256;                 # a normal Perl scalar now
    }
    # for older Perls, import into current package:
    use bignum qw/hex oct/;
    print hex("0x1234567890123490");
    print oct("01234567890123490");</code></pre><h2>DESCRIPTION</h2> <h3>Literal numeric constants</h3>
<p>By default, every literal integer becomes a Math::BigInt object, and literal non-integer becomes a Math::BigFloat object. Whether a numeric literal is considered an integer or non-integers depends only on the value of the constant, not on how it is represented. For instance, the constants 3.14e2 and 0x1.3ap8 become Math::BigInt objects, because they both represent the integer value decimal 314.</p>
<p>The default &quot;use bignum;&quot; is equivalent to</p>

<pre>    use bignum downgrade =&gt; &quot;Math::BigInt&quot;, upgrade =&gt; &quot;Math::BigFloat&quot;;
</pre>
<p>The classes used for integers and non-integers can be set at compile time with the &quot;downgrade&quot; and &quot;upgrade&quot; options, for example</p>

<pre>    # use Math::BigInt for integers and Math::BigRat for non-integers
    use bignum upgrade =&gt; &quot;Math::BigRat&quot;;
</pre>
<p>Note that disabling downgrading and upgrading does not affect how numeric literals are converted to objects</p>

<pre>    # disable both downgrading and upgrading
    use bignum downgrade =&gt; undef, upgrade =&gt; undef;
    $x = 2.4;       # becomes 2.4 as a Math::BigFloat
    $y = 2;         # becomes 2 as a Math::BigInt
</pre> <h3>Upgrading and downgrading</h3>
<p>By default, when the result of a computation is an integer, an Inf, or a NaN, the result is downgraded even when all the operands are instances of the upgrade class.</p>

<pre>    use bignum;
    $x = 2.4;       # becomes 2.4 as a Math::BigFloat
    $y = 1.2;       # becomes 1.2 as a Math::BigFloat
    $z = $x / $y;   # becomes 2 as a Math::BigInt due to downgrading
</pre>
<p>Equivalently, by default, when the result of a computation is a finite non-integer, the result is upgraded even when all the operands are instances of the downgrade class.</p>

<pre>    use bignum;
    $x = 7;         # becomes 7 as a Math::BigInt
    $y = 2;         # becomes 2 as a Math::BigInt
    $z = $x / $y;   # becomes 3.5 as a Math::BigFloat due to upgrading
</pre>
<p>The classes used for downgrading and upgrading can be set at runtime with the &quot;<b>downgrade()</b>&quot; and &quot;<b>upgrade()</b>&quot; methods, but see &quot;CAVEATS&quot; below.</p>
<p>The upgrade and downgrade classes don't have to be Math::BigInt and Math::BigFloat. For example, to use Math::BigRat as the upgrade class, use</p>

<pre>    use bignum upgrade =&gt; &quot;Math::BigRat&quot;;
    $x = 2;         # becomes 2 as a Math::BigInt
    $y = 3.6;       # becomes 18/5 as a Math::BigRat
</pre>
<p>The upgrade and downgrade classes can be modified at runtime</p>

<pre>    use bignum;
    $x = 3;         # becomes 3 as a Math::BigInt
    $y = 2;         # becomes 2 as a Math::BigInt
    $z = $x / $y;   # becomes 1.5 as a Math::BigFlaot
    bignum -&gt; upgrade(&quot;Math::BigRat&quot;);
    $w = $x / $y;   # becomes 3/2 as a Math::BigRat
</pre>
<p>Disabling downgrading doesn't change the fact that literal constant integers are converted to the downgrade class, it only prevents downgrading as a result of a computation. E.g.,</p>

<pre>    use bignum downgrade =&gt; undef;
    $x = 2;         # becomes 2 as a Math::BigInt
    $y = 2.4;       # becomes 2.4 as a Math::BigFloat
    $z = 1.2;       # becomes 1.2 as a Math::BigFloat
    $w = $x / $y;   # becomes 2 as a Math::BigFloat due to no downgrading
</pre>
<p>If you want all numeric literals, both integers and non-integers, to become Math::BigFloat objects, use the bigfloat pragma.</p>
<p>Equivalently, disabling upgrading doesn't change the fact that literal constant non-integers are converted to the upgrade class, it only prevents upgrading as a result of a computation. E.g.,</p>

<pre>    use bignum upgrade =&gt; undef;
    $x = 2.5;       # becomes 2.5 as a Math::BigFloat
    $y = 7;         # becomes 7 as a Math::BigInt
    $z = 2;         # becomes 2 as a Math::BigInt
    $w = $x / $y;   # becomes 3 as a Math::BigInt due to no upgrading
</pre>
<p>If you want all numeric literals, both integers and non-integers, to become Math::BigInt objects, use the bigint pragma.</p>
<p>You can even do</p>

<pre>    use bignum upgrade =&gt; &quot;Math::BigRat&quot;, upgrade =&gt; undef;
</pre>
<p>which converts all integer literals to Math::BigInt objects and all non-integer literals to Math::BigRat objects. However, when the result of a computation involving two Math::BigInt objects results in a non-integer (e.g., 7/2), the result will be truncted to a Math::BigInt rather than being upgraded to a Math::BigRat, since upgrading is disabled.</p> <h3>Overloading</h3>
<p>Since all numeric literals become objects, you can call all the usual methods from Math::BigInt and Math::BigFloat on them. This even works to some extent on expressions:</p>

<pre>    perl -Mbignum -le '$x = 1234; print $x-&gt;bdec()'
    perl -Mbignum -le 'print 1234-&gt;copy()-&gt;binc();'
    perl -Mbignum -le 'print 1234-&gt;copy()-&gt;binc()-&gt;badd(6);'
</pre> <h3>Options</h3>
<p>&quot;bignum&quot; recognizes some options that can be passed while loading it via via &quot;use&quot;. The following options exist:</p>
<dl> 
<dt>a or accuracy</dt> 
<dd>This sets the accuracy for all math operations. The argument must be greater than or equal to zero. See Math::BigInt's <b>bround()</b> method for details.  <pre>    perl -Mbignum=a,50 -le 'print sqrt(20)'
    </pre> <p>Note that setting precision and accuracy at the same time is not possible.</p> </dd> 
<dt>p or precision</dt> 
<dd>This sets the precision for all math operations. The argument can be any integer. Negative values mean a fixed number of digits after the dot, while a positive value rounds to this digit left from the dot. 0 means round to integer. See Math::BigInt's <b>bfround()</b> method for details.  <pre>    perl -Mbignum=p,-50 -le 'print sqrt(20)'
    </pre> <p>Note that setting precision and accuracy at the same time is not possible.</p> </dd> 
<dt>l, lib, try, or only</dt> 
<dd>Load a different math lib, see &quot;Math Library&quot;.  <pre>    perl -Mbignum=l,GMP -e 'print 2 ** 512'
    perl -Mbignum=lib,GMP -e 'print 2 ** 512'
    perl -Mbignum=try,GMP -e 'print 2 ** 512'
    perl -Mbignum=only,GMP -e 'print 2 ** 512'
    </pre> </dd> 
<dt>hex</dt> 
<dd>Override the built-in <b>hex()</b> method with a version that can handle big numbers. This overrides it by exporting it to the current package. Under Perl v5.10.0 and higher, this is not so necessary, as <b>hex()</b> is lexically overridden in the current scope whenever the &quot;bignum&quot; pragma is active.</dd> 
<dt>oct</dt> 
<dd>Override the built-in <b>oct()</b> method with a version that can handle big numbers. This overrides it by exporting it to the current package. Under Perl v5.10.0 and higher, this is not so necessary, as <b>oct()</b> is lexically overridden in the current scope whenever the &quot;bignum&quot; pragma is active.</dd> 
<dt>v or version</dt> 
<dd>this prints out the name and version of the modules and then exits.  <pre>    perl -Mbignum=v
    </pre> </dd>
</dl> <h3>Math Library</h3>
<p>Math with the numbers is done (by default) by a backend library module called Math::BigInt::Calc. The default is equivalent to saying:</p>

<pre>    use bignum lib =&gt; 'Calc';
</pre>
<p>you can change this by using:</p>

<pre>    use bignum lib =&gt; 'GMP';
</pre>
<p>The following would first try to find Math::BigInt::Foo, then Math::BigInt::Bar, and if this also fails, revert to Math::BigInt::Calc:</p>

<pre>    use bignum lib =&gt; 'Foo,Math::BigInt::Bar';
</pre>
<p>Using c&lt;lib&gt; warns if none of the specified libraries can be found and Math::BigInt and Math::BigFloat fell back to one of the default libraries. To suppress this warning, use &quot;try&quot; instead:</p>

<pre>    use bignum try =&gt; 'GMP';
</pre>
<p>If you want the code to die instead of falling back, use &quot;only&quot; instead:</p>

<pre>    use bignum only =&gt; 'GMP';
</pre>
<p>Please see respective module documentation for further details.</p> <h3>Method calls</h3>
<p>Since all numbers are now objects, you can use the methods that are part of the Math::BigInt and Math::BigFloat API.</p>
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
<p>See the documentation about the copy constructor and &quot;=&quot; in overload, as well as the documentation in Math::BigFloat for further details.</p> <h3>Methods</h3>
<dl> 
<dt><b>inf()</b></dt> 
<dd>A shortcut to return &quot;inf&quot; as an object. Useful because Perl does not always handle bareword &quot;inf&quot; properly.</dd> 
<dt><b>NaN()</b></dt> 
<dd>A shortcut to return &quot;NaN&quot; as an object. Useful because Perl does not always handle bareword &quot;NaN&quot; properly.</dd> 
<dt>e</dt> 
<dd> <pre>    # perl -Mbignum=e -wle 'print e'
    </pre> <p>Returns Euler's number &quot;e&quot;, aka <b>exp</b>(1) (= 2.7182818284...).</p> </dd> 
<dt>PI</dt> 
<dd> <pre>    # perl -Mbignum=PI -wle 'print PI'
    </pre> <p>Returns PI (= 3.1415926532..).</p> </dd> 
<dt><b>bexp()</b></dt> 
<dd> <pre>    bexp($power, $accuracy);
    </pre> <p>Returns Euler's number &quot;e&quot; raised to the appropriate power, to the wanted accuracy.</p> <p>Example:</p>  <pre>    # perl -Mbignum=bexp -wle 'print bexp(1,80)'
    </pre> </dd> 
<dt><b>bpi()</b></dt> 
<dd> <pre>    bpi($accuracy);
    </pre> <p>Returns PI to the wanted accuracy.</p> <p>Example:</p>  <pre>    # perl -Mbignum=bpi -wle 'print bpi(80)'
    </pre> </dd> 
<dt><b>accuracy()</b></dt> 
<dd>Set or get the accuracy.</dd> 
<dt><b>precision()</b></dt> 
<dd>Set or get the precision.</dd> 
<dt><b>round_mode()</b></dt> 
<dd>Set or get the rounding mode.</dd> 
<dt><b>div_scale()</b></dt> 
<dd>Set or get the division scale.</dd> 
<dt><b>upgrade()</b></dt> 
<dd>Set or get the class that the downgrade class upgrades to, if any. Set the upgrade class to &quot;undef&quot; to disable upgrading. See &quot;/CAVEATS&quot; below.</dd> 
<dt><b>downgrade()</b></dt> 
<dd>Set or get the class that the upgrade class downgrades to, if any. Set the downgrade class to &quot;undef&quot; to disable upgrading. See &quot;CAVEATS&quot; below.</dd> 
<dt><b>in_effect()</b></dt> 
<dd> <pre>    use bignum;
    print &quot;in effect\n&quot; if bignum::in_effect;       # true
    {
        no bignum;
        print &quot;in effect\n&quot; if bignum::in_effect;   # false
    }
    </pre> <p>Returns true or false if &quot;bignum&quot; is in effect in the current scope.</p> <p>This method only works on Perl v5.9.4 or later.</p> </dd>
</dl> <h2>CAVEATS</h2>
<dl> 
<dt>The <b>upgrade()</b> and <b>downgrade()</b> methods</dt> 
<dd>Note that setting both the upgrade and downgrade classes at runtime with the &quot;<b>upgrade()</b>&quot; and &quot;<b>downgrade()</b>&quot; methods, might not do what you expect:  <pre>    # Assuming that downgrading and upgrading hasn't been modified so far, so
    # the downgrade and upgrade classes are Math::BigInt and Math::BigFloat,
    # respectively, the following sets the upgrade class to Math::BigRat, i.e.,
    # makes Math::BigInt upgrade to Math::BigRat:
    bignum -&gt; upgrade(&quot;Math::BigRat&quot;);
    # The following sets the downgrade class to Math::BigInt::Lite, i.e., makes
    # the new upgrade class Math::BigRat downgrade to Math::BigInt::Lite
    bignum -&gt; downgrade(&quot;Math::BigInt::Lite&quot;);
    # Note that at this point, it is still Math::BigInt, not Math::BigInt::Lite,
    # that upgrades to Math::BigRat, so to get Math::BigInt::Lite to upgrade to
    # Math::BigRat, we need to do the following (again):
    bignum -&gt; upgrade(&quot;Math::BigRat&quot;);
    </pre> <p>A simpler way to do this at runtime is to use <b>import()</b>,</p>  <pre>    bignum -&gt; import(upgrade =&gt; &quot;Math::BigRat&quot;,
                     downgrade =&gt; &quot;Math::BigInt::Lite&quot;);
    </pre> </dd> 
<dt>Hexadecimal, octal, and binary floating point literals</dt> 
<dd>Perl (and this module) accepts hexadecimal, octal, and binary floating point literals, but use them with care with Perl versions before v5.32.0, because some versions of Perl silently give the wrong result.</dd> 
<dt>Operator vs literal overloading</dt> 
<dd>&quot;bigrat&quot; works by overloading handling of integer and floating point literals, converting them to Math::BigRat objects. <p>This means that arithmetic involving only string values or string literals are performed using Perl's built-in operators.</p> <p>For example:</p>  <pre>    use bigrat;
    my $x = &quot;900000000000000009&quot;;
    my $y = &quot;900000000000000007&quot;;
    print $x - $y;
    </pre> <p>outputs 0 on default 32-bit builds, since &quot;bignum&quot; never sees the string literals. To ensure the expression is all treated as &quot;Math::BigFloat&quot; objects, use a literal number in the expression:</p>  <pre>    print +(0+$x) - $y;
    </pre> </dd> 
<dt>Ranges</dt> 
<dd>Perl does not allow overloading of ranges, so you can neither safely use ranges with &quot;bignum&quot; endpoints, nor is the iterator variable a &quot;Math::BigFloat&quot;.  <pre>    use 5.010;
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
<dd>&quot;bignum&quot; overrides these routines with versions that can also handle big integer values. Under Perl prior to version v5.9.4, however, this will not happen unless you specifically ask for it with the two import tags &quot;hex&quot; and &quot;oct&quot; - and then it will be global and cannot be disabled inside a scope with &quot;no bignum&quot;:  <pre>    use bignum qw/hex oct/;
    print hex(&quot;0x1234567890123456&quot;);
    {
        no bignum;
        print hex(&quot;0x1234567890123456&quot;);
    }
    </pre> <p>The second call to <b>hex()</b> will warn about a non-portable constant.</p> <p>Compare this to:</p>  <pre>    use bignum;
    # will warn only under Perl older than v5.9.4
    print hex(&quot;0x1234567890123456&quot;);
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Some cool command line examples to impress the Python crowd ;)</p>

<pre>    perl -Mbignum -le 'print sqrt(33)'
    perl -Mbignum -le 'print 2**255'
    perl -Mbignum -le 'print 4.5+2**255'
    perl -Mbignum -le 'print 3/7 + 5/7 + 8/3'
    perl -Mbignum -le 'print 123-&gt;is_odd()'
    perl -Mbignum -le 'print log(2)'
    perl -Mbignum -le 'print exp(1)'
    perl -Mbignum -le 'print 2 ** 0.5'
    perl -Mbignum=a,65 -le 'print 2 ** 0.2'
    perl -Mbignum=l,GMP -le 'print 7 ** 7777'
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-bignum at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=bignum&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc bignum
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;https://github.com/pjacklam/p5-bignum&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=bignum&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/bignum&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=bignum&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>bigint and bigrat.</p>
<p>Math::BigInt, Math::BigFloat, Math::BigRat and Math::Big as well as Math::BigInt::FastCalc, Math::BigInt::Pari and Math::BigInt::GMP.</p> <h2>AUTHORS</h2>
<ul> <li>(C) by Tels &lt;http://bloodgate.com/&gt; in early 2002 - 2007.</li> <li>Maintained by Peter John Acklam &lt;pjacklam@gmail.com&gt;, 2014-.</li>
</ul>
