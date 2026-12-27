---
title: "bigfloat(3)"
name: "bigfloat"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigfloat/"
description: "bigfloat – transparent big floating point number support for Perl"
---

<p>bigfloat – transparent big floating point number support for Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use bigfloat;
    $x = 2 + 4.5;                       # Math::BigFloat 6.5
    print 2 ** 512 * 0.1;               # Math::BigFloat 134...09.6
    print inf + 42;                     # Math::BigFloat inf
    print NaN * 7;                      # Math::BigFloat NaN
    print hex("0x1234567890123490");    # Perl v5.10.0 or later
    {
        no bigfloat;
        print 2 ** 256;                 # a normal Perl scalar now
    }
    # for older Perls, import into current package:
    use bigfloat qw/hex oct/;
    print hex("0x1234567890123490");
    print oct("01234567890123490");</code></pre><h2>DESCRIPTION</h2>
<p>All numeric literals in the given scope are converted to Math::BigFloat objects.</p>
<p>All operators (including basic math operations) except the range operator &quot;..&quot; are overloaded.</p>
<p>So, the following:</p>

<pre>    use bigfloat;
    $x = 1234;
</pre>
<p>creates a Math::BigFloat and stores a reference to in $x. This happens transparently and behind your back, so to speak.</p>
<p>You can see this with the following:</p>

<pre>    perl -Mbigfloat -le 'print ref(1234)'
</pre>
<p>Since numbers are actually objects, you can call all the usual methods from Math::BigFloat on them. This even works to some extent on expressions:</p>

<pre>    perl -Mbigfloat -le '$x = 1234; print $x-&gt;bdec()'
    perl -Mbigfloat -le 'print 1234-&gt;copy()-&gt;binc();'
    perl -Mbigfloat -le 'print 1234-&gt;copy()-&gt;binc-&gt;badd(6);'
    perl -Mbigfloat -le 'print +(1234)-&gt;copy()-&gt;binc()'
</pre>
<p>(Note that print doesn't do what you expect if the expression starts with '(' hence the &quot;+&quot;)</p>
<p>You can even chain the operations together as usual:</p>

<pre>    perl -Mbigfloat -le 'print 1234-&gt;copy()-&gt;binc-&gt;badd(6);'
    1241
</pre>
<p>Please note the following does not work as expected (prints nothing), since overloading of '..' is not yet possible in Perl (as of v5.8.0):</p>

<pre>    perl -Mbigfloat -le 'for (1..2) { print ref($_); }'
</pre> <h3>Options</h3>
<p>&quot;bigfloat&quot; recognizes some options that can be passed while loading it via via &quot;use&quot;. The following options exist:</p>
<dl> 
<dt>a or accuracy</dt> 
<dd>This sets the accuracy for all math operations. The argument must be greater than or equal to zero. See Math::BigInt's <b>bround()</b> method for details.  <pre>    perl -Mbigfloat=a,50 -le 'print sqrt(20)'
    </pre> <p>Note that setting precision and accuracy at the same time is not possible.</p> </dd> 
<dt>p or precision</dt> 
<dd>This sets the precision for all math operations. The argument can be any integer. Negative values mean a fixed number of digits after the dot, while a positive value rounds to this digit left from the dot. 0 means round to integer. See Math::BigInt's <b>bfround()</b> method for details.  <pre>    perl -Mbigfloat=p,-50 -le 'print sqrt(20)'
    </pre> <p>Note that setting precision and accuracy at the same time is not possible.</p> </dd> 
<dt>t or trace</dt> 
<dd>This enables a trace mode and is primarily for debugging.</dd> 
<dt>l, lib, try, or only</dt> 
<dd>Load a different math lib, see &quot;Math Library&quot;.  <pre>    perl -Mbigfloat=l,GMP -e 'print 2 ** 512'
    perl -Mbigfloat=lib,GMP -e 'print 2 ** 512'
    perl -Mbigfloat=try,GMP -e 'print 2 ** 512'
    perl -Mbigfloat=only,GMP -e 'print 2 ** 512'
    </pre> </dd> 
<dt>hex</dt> 
<dd>Override the built-in <b>hex()</b> method with a version that can handle big numbers. This overrides it by exporting it to the current package. Under Perl v5.10.0 and higher, this is not so necessary, as <b>hex()</b> is lexically overridden in the current scope whenever the &quot;bigfloat&quot; pragma is active.</dd> 
<dt>oct</dt> 
<dd>Override the built-in <b>oct()</b> method with a version that can handle big numbers. This overrides it by exporting it to the current package. Under Perl v5.10.0 and higher, this is not so necessary, as <b>oct()</b> is lexically overridden in the current scope whenever the &quot;bigfloat&quot; pragma is active.</dd> 
<dt>v or version</dt> 
<dd>this prints out the name and version of the modules and then exits.  <pre>    perl -Mbigfloat=v
    </pre> </dd>
</dl> <h3>Math Library</h3>
<p>Math with the numbers is done (by default) by a backend library module called Math::BigInt::Calc. The default is equivalent to saying:</p>

<pre>    use bigfloat lib =&gt; 'Calc';
</pre>
<p>you can change this by using:</p>

<pre>    use bigfloat lib =&gt; 'GMP';
</pre>
<p>The following would first try to find Math::BigInt::Foo, then Math::BigInt::Bar, and if this also fails, revert to Math::BigInt::Calc:</p>

<pre>    use bigfloat lib =&gt; 'Foo,Math::BigInt::Bar';
</pre>
<p>Using c&lt;lib&gt; warns if none of the specified libraries can be found and Math::BigInt fell back to one of the default libraries. To suppress this warning, use c&lt;try&gt; instead:</p>

<pre>    use bigfloat try =&gt; 'GMP';
</pre>
<p>If you want the code to die instead of falling back, use &quot;only&quot; instead:</p>

<pre>    use bigfloat only =&gt; 'GMP';
</pre>
<p>Please see respective module documentation for further details.</p> <h3>Method calls</h3>
<p>Since all numbers are now objects, you can use all methods that are part of the Math::BigFloat API.</p>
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
<dd>A shortcut to return Math::BigFloat-&gt;<b>binf()</b>. Useful because Perl does not always handle bareword &quot;inf&quot; properly.</dd> 
<dt><b>NaN()</b></dt> 
<dd>A shortcut to return Math::BigFloat-&gt;<b>bnan()</b>. Useful because Perl does not always handle bareword &quot;NaN&quot; properly.</dd> 
<dt>e</dt> 
<dd> <pre>    # perl -Mbigfloat=e -wle 'print e'
    </pre> <p>Returns Euler's number &quot;e&quot;, aka <b>exp</b>(1)</p> </dd> 
<dt>PI</dt> 
<dd> <pre>    # perl -Mbigfloat=PI -wle 'print PI'
    </pre> <p>Returns PI.</p> </dd> 
<dt><b>bexp()</b></dt> 
<dd> <pre>    bexp($power, $accuracy);
    </pre> <p>Returns Euler's number &quot;e&quot; raised to the appropriate power, to the wanted accuracy.</p> <p>Example:</p>  <pre>    # perl -Mbigfloat=bexp -wle 'print bexp(1,80)'
    </pre> </dd> 
<dt><b>bpi()</b></dt> 
<dd> <pre>    bpi($accuracy);
    </pre> <p>Returns PI to the wanted accuracy.</p> <p>Example:</p>  <pre>    # perl -Mbigfloat=bpi -wle 'print bpi(80)'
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
<dd>Set or get the class that the downgrade class upgrades to, if any. Set the upgrade class to &quot;undef&quot; to disable upgrading. <p>Upgrading is disabled by default.</p> </dd> 
<dt><b>downgrade()</b></dt> 
<dd>Set or get the class that the upgrade class downgrades to, if any. Set the downgrade class to &quot;undef&quot; to disable upgrading. <p>Downgrading is disabled by default.</p> </dd> 
<dt><b>in_effect()</b></dt> 
<dd> <pre>    use bigfloat;
    print &quot;in effect\n&quot; if bigfloat::in_effect;       # true
    {
        no bigfloat;
        print &quot;in effect\n&quot; if bigfloat::in_effect;   # false
    }
    </pre> <p>Returns true or false if &quot;bigfloat&quot; is in effect in the current scope.</p> <p>This method only works on Perl v5.9.4 or later.</p> </dd>
</dl> <h2>CAVEATS</h2>
<dl> 
<dt>Hexadecimal, octal, and binary floating point literals</dt> 
<dd>Perl (and this module) accepts hexadecimal, octal, and binary floating point literals, but use them with care with Perl versions before v5.32.0, because some versions of Perl silently give the wrong result.</dd> 
<dt>Operator vs literal overloading</dt> 
<dd>&quot;bigrat&quot; works by overloading handling of integer and floating point literals, converting them to Math::BigRat objects. <p>This means that arithmetic involving only string values or string literals are performed using Perl's built-in operators.</p> <p>For example:</p>  <pre>    use bigrat;
    my $x = &quot;900000000000000009&quot;;
    my $y = &quot;900000000000000007&quot;;
    print $x - $y;
    </pre> <p>outputs 0 on default 32-bit builds, since &quot;bigfloat&quot; never sees the string literals. To ensure the expression is all treated as &quot;Math::BigFloat&quot; objects, use a literal number in the expression:</p>  <pre>    print +(0+$x) - $y;
    </pre> </dd> 
<dt>Ranges</dt> 
<dd>Perl does not allow overloading of ranges, so you can neither safely use ranges with &quot;bigfloat&quot; endpoints, nor is the iterator variable a &quot;Math::BigFloat&quot;.  <pre>    use 5.010;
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
<dd>&quot;bigfloat&quot; overrides these routines with versions that can also handle big integer values. Under Perl prior to version v5.9.4, however, this will not happen unless you specifically ask for it with the two import tags &quot;hex&quot; and &quot;oct&quot; - and then it will be global and cannot be disabled inside a scope with &quot;no bigfloat&quot;:  <pre>    use bigfloat qw/hex oct/;
    print hex(&quot;0x1234567890123456&quot;);
    {
        no bigfloat;
        print hex(&quot;0x1234567890123456&quot;);
    }
    </pre> <p>The second call to <b>hex()</b> will warn about a non-portable constant.</p> <p>Compare this to:</p>  <pre>    use bigfloat;
    # will warn only under Perl older than v5.9.4
    print hex(&quot;0x1234567890123456&quot;);
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Some cool command line examples to impress the Python crowd ;)</p>

<pre>    perl -Mbigfloat -le 'print sqrt(33)'
    perl -Mbigfloat -le 'print 2**255'
    perl -Mbigfloat -le 'print 4.5+2**255'
    perl -Mbigfloat -le 'print 3/7 + 5/7 + 8/3'
    perl -Mbigfloat -le 'print 123-&gt;is_odd()'
    perl -Mbigfloat -le 'print log(2)'
    perl -Mbigfloat -le 'print exp(1)'
    perl -Mbigfloat -le 'print 2 ** 0.5'
    perl -Mbigfloat=a,65 -le 'print 2 ** 0.2'
    perl -Mbigfloat=l,GMP -le 'print 7 ** 7777'
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-bignum at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=bignum&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc bigfloat
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub <p>&lt;https://github.com/pjacklam/p5-bignum&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=bignum&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/bignum&gt;</p> </li> <li>CPAN Testers Matrix <p>&lt;http://matrix.cpantesters.org/?dist=bignum&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>bigint and bigrat.</p>
<p>Math::BigInt, Math::BigFloat, Math::BigRat and Math::Big as well as Math::BigInt::FastCalc, Math::BigInt::Pari and Math::BigInt::GMP.</p> <h2>AUTHORS</h2>
<ul> <li>(C) by Tels &lt;http://bloodgate.com/&gt; in early 2002 - 2007.</li> <li>Maintained by Peter John Acklam &lt;pjacklam@gmail.com&gt;, 2014-.</li>
</ul>
