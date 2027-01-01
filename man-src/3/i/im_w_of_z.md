---
title: "im_w_of_z(3)"
name: "im_w_of_z"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im_w_of_z/"
description: "w_of_z, im_w_of_x – Faddeeva's rescaled complex error function"
---

<p>w_of_z, im_w_of_x – Faddeeva's rescaled complex error function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double _Complex w_of_z ( double _Complex z );
double im_w_of_x ( double x );</code></pre><h2>DESCRIPTION</h2>
<p>Faddeeva's rescaled complex error function w(z), also called the plasma dispersion function.</p>
<p><b>w_of_z</b> returns w(z) = exp(-z^2) * erfc(-i*z).</p>
<p><b>im_w_of_x</b> returns Im[w(x)].</p> <h2>REFERENCES</h2>
<p>To compute w(z), a combination of two algorithms is used:</p>
<p>For sufficiently large |z|, a continued-fraction expansion similar to those described by Gautschi (1970) and Poppe &amp; Wijers (1990).</p>
<p>Otherwise, Algorithm 916 by Zaghloul &amp; Ali (2011), which is generally competitive at small |z|, and more accurate than the Poppe &amp; Wijers expansion in some regions, e.g. in the vicinity of z=1+i.</p>
<p>To compute Im[w(x)], Chebyshev polynomials and continous fractions are used.</p>
<p>Milton Abramowitz and Irene M. Stegun, &quot;Handbook of Mathematical Functions&quot;, National Bureau of Standards (1964): Formula (7.1.3) introduces the nameless function w(z).</p>
<p>Walter Gautschi, &quot;Efficient computation of the complex error function,&quot; SIAM J. Numer. Anal. 7, 187 (1970).</p>
<p>G. P. M. Poppe and C. M. J. Wijers, &quot;More efficient computation of the complex error function,&quot; ACM Trans. Math. Soft. 16, 38 (1990).</p>
<p>Mofreh R. Zaghloul and Ahmed N. Ali, &quot;Algorithm 916: Computing the Faddeyeva and Voigt Functions,&quot; ACM Trans. Math. Soft. 38, 15 (2011).</p>
<p>Steven G. Johnson, http://ab-initio.mit.edu/Faddeeva</p>
<p>The implementation of <b>im_w_of_x</b> is self-contained. It has been entirely rewritten for libcerf-2.5, and now guarantees a relative accuracy of 2.37e-16 for |x| &lt; 12.</p>
<p>The piecewise polynomial approximation for intermediate values of |x| is explained in Wuttke and Kleinknecht, &quot;Code generation for piecewise Chebyshev approximation&quot; (submitted; preprint available from the authors).</p> <h2>SEE ALSO</h2>
<p>This function is used to compute several other complex error functions: <b><a href="/docs/linux/man/3-dawson/">dawson</a>(3)</b>, <b>voigt(3)</b>, <b><a href="/docs/linux/man/3-cerf/">cerf</a>(3)</b>, <b><a href="/docs/linux/man/3-erfcx/">erfcx</a>(3)</b>, <b><a href="/docs/linux/man/3-erfi/">erfi</a>(3)</b>.</p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Steven G. Johnson, http://math.mit.edu/~stevenj, <br/> Massachusetts Institute of Technology, <br/> researched the numerics, and implemented the Faddeeva function.</p>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> reorganized the code into a library, and wrote this man page.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2012 Massachusetts Institute of Technology</p>
<p>Copyright (c) 2013 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
