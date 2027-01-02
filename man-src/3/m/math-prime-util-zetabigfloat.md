---
title: "Math::Prime::Util::ZetaBigFloat(3)"
name: "math-prime-util-zetabigfloat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-zetabigfloat/"
description: "Math::Prime::Util::ZetaBigFloat – Perl Big Float versions of Riemann Zeta and R functions"
---

<p>Math::Prime::Util::ZetaBigFloat – Perl Big Float versions of Riemann Zeta and R functions</p> <h2>VERSION</h2>
<p>Version 0.74</p> <h2>SYNOPSIS</h2>
<p>Math::BigFloat versions`of the Riemann Zeta and Riemann R functions. These are kept in a separate module because they use a lot of big tables that we'd prefer to only load if needed.</p><h2>DESCRIPTION</h2>
<p>Pure Perl implementations of Riemann Zeta and Riemann R using Math::BigFloat. These functions are used if:</p>
<dl> 
<dt>The input is a BigInt, a BigFloat, or the bignum module has been loaded.</dt> 
 
<dt>The Math::Prime::Util::GMP module is not available or old.</dt> 

</dl>
<p>If you use these functions a lot, I <b>highly</b> recommend you install Math::Prime::Util::GMP, which the main Math::Prime::Util functions will find. These give <b>much</b> better performance, and better accuracy. You can also use Math::Pari and Math::MPFR for the Riemann Zeta function.</p> <h2>FUNCTIONS</h2> <h3>RiemannZeta</h3>
<pre>  my $z = RiemannZeta($s);
</pre>
<p>Given a floating point input &quot;s&quot; where &quot;s &gt;= 0.5&quot;, returns the floating point value of ζ(s)-1, where ζ(s) is the Riemann zeta function. One is subtracted to ensure maximum precision for large values of &quot;s&quot;. The zeta function is the sum from k=1 to infinity of &quot;1 / k^s&quot;</p>
<p>Results are calculated using either Borwein (1991) algorithm 2, or the basic series. Full input accuracy is attempted, but there are defects in Math::BigFloat with high accuracy computations that make this difficult.</p> <h3>RiemannR</h3>
<pre>  my $r = RiemannR($x);
</pre>
<p>Given a positive non-zero floating point input, returns the floating point value of Riemann's R function. Riemann's R function gives a very close approximation to the prime counting function.</p>
<p>Accuracy should be about 35 digits.</p> <h2>LIMITATIONS</h2>
<p>Bugs in Math::BigFloat (RT 43692, RT 77105) cause many problems with this code. I've attempted to work around them, but it is possible there are cases they miss.</p>
<p>The accuracy goals (35 digits) are sometimes missed by a digit or two.</p> <h2>PERFORMANCE</h2>
<p>Performance is quite bad.</p> <h2>SEE ALSO</h2>
<p>Math::Prime::Util</p>
<p>Math::Prime::Util::GMP</p>
<p>Math::MPFR</p>
<p>Math::Pari</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
