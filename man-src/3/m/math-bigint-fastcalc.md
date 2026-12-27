---
title: "Math::BigInt::FastCalc(3)"
name: "math-bigint-fastcalc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigint-fastcalc/"
description: "Math::BigInt::FastCalc – Math::BigInt::Calc with some XS for more speed"
---

<p>Math::BigInt::FastCalc – Math::BigInt::Calc with some XS for more speed</p> <h2>SYNOPSIS</h2>
<pre><code>    # to use it with Math::BigInt
    use Math::BigInt lib =&gt; 'FastCalc';
    # to use it with Math::BigFloat
    use Math::BigFloat lib =&gt; 'FastCalc';
    # to use it with Math::BigRat
    use Math::BigRat lib =&gt; 'FastCalc';</code></pre><h2>DESCRIPTION</h2>
<p>Math::BigInt::FastCalc inherits from Math::BigInt::Calc.</p>
<p>Provides support for big integer calculations. Not intended to be used by other modules. Other modules which sport the same functions can also be used to support Math::BigInt, like Math::BigInt::GMP or Math::BigInt::Pari.</p>
<p>In order to allow for multiple big integer libraries, Math::BigInt was rewritten to use library modules for core math routines. Any module which follows the same API as this can be used instead by using the following:</p>

<pre>    use Math::BigInt lib =&gt; 'libname';
</pre>
<p>'libname' is either the long name ('Math::BigInt::Pari'), or only the short version like 'Pari'. To use this library:</p>

<pre>    use Math::BigInt lib =&gt; 'FastCalc';
</pre>
<p>The default behaviour is to chose the best internal representation of big integers, but the base length used in the internal representation can be specified explicitly. Note that this must be done before Math::BigInt is loaded. For example,</p>

<pre>    use Math::BigInt::FastCalc base_len =&gt; 3;
    use Math::BigInt lib =&gt; 'FastCalc';
</pre> <h2>STORAGE</h2>
<p>Math::BigInt::FastCalc works exactly like Math::BigInt::Calc. Numbers are stored in decimal form chopped into parts.</p> <h2>METHODS</h2>
<p>The following functions are now implemented in FastCalc.xs:</p>

<pre>    _is_odd         _is_even        _is_one         _is_zero
    _is_two         _is_ten
    _zero           _one            _two            _ten
    _acmp           _len
    _inc            _dec
    __strip_zeros   _copy
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-math-bigint-fastcalc at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Ticket/Create.html?Queue=Math-BigInt-FastCalc&gt; (requires login). We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>After installing, you can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Math::BigInt::FastCalc
</pre>
<p>You can also look for information at:</p>
<dl> 
<dt>GitHub</dt> 
<dd>&lt;https://github.com/pjacklam/p5-Math-BigInt-FastCalc&gt;</dd> 
<dt>RT: CPAN's request tracker</dt> 
<dd>&lt;https://rt.cpan.org/Dist/Display.html?Name=Math-BigInt-FastCalc&gt;</dd> 
<dt>MetaCPAN</dt> 
<dd>&lt;https://metacpan.org/release/Math-BigInt-FastCalc&gt;</dd> 
<dt>CPAN Testers Matrix</dt> 
<dd>&lt;http://matrix.cpantesters.org/?dist=Math-BigInt-FastCalc&gt;</dd>
</dl> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Original math code by Mark Biggar, rewritten by Tels &lt;http://bloodgate.com/&gt; in late 2000.</p>
<p>Separated from Math::BigInt and shaped API with the help of John Peacock.</p>
<p>Fixed, sped-up and enhanced by Tels http://bloodgate.com 2001-2003. Further streamlining (api_version 1 etc.) by Tels 2004-2007.</p>
<p>Maintained by Peter John Acklam &lt;pjacklam@gmail.com&gt; 2010-2021.</p> <h2>SEE ALSO</h2>
<p>Math::BigInt::Lib for a description of the API.</p>
<p>Alternative libraries Math::BigInt::Calc, Math::BigInt::GMP, and Math::BigInt::Pari.</p>
<p>Some of the modules that use these libraries Math::BigInt, Math::BigFloat, and Math::BigRat.</p>
