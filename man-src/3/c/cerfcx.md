---
title: "cerfcx(3)"
name: "cerfcx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cerfcx/"
description: "cerfcx, erfcx – underflow-compensated complementary error function"
---

<p>cerfcx, erfcx – underflow-compensated complementary error function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double _Complex cerfcx ( double _Complex z );
double erfcx ( double x );</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>cerfcx</b> is an underflow-compensated variant of the complex error function: erfcx(z) = exp(z^2) erfc(z).</p>
<p>The function <b>erfcx</b> takes a real argument and returns a real result.</p> <h2>REFERENCES</h2>
<p>The implementation of <b>cerfcx</b> is a thin wrapper around Faddeeva's function <b>w_of_z</b>.</p>
<p>The implementation of <b>erfcx</b> is self-contained. It has been entirely rewritten for libcerf-2.5, and now guarantees a relative accuracy of 2.34e-16 for x &lt; 12.</p>
<p>The piecewise polynomial approximation for intermediate values of |x| is explained in Wuttke and Kleinknecht, &quot;Code generation for piecewise Chebyshev approximation&quot; (submitted; preprint available from the authors).</p> <h2>SEE ALSO</h2>
<p>Related complex error functions in liberfc: <b>w_of_z</b>(3), <b>dawson</b>(3), <b>voigt</b>(3), <b><a href="/docs/linux/man/3-cerf/">cerf</a></b>(3), <b>erfi</b>(3).</p>
<p>The real error function comes with recent versions of glibc, as requested by the C99 standard: <b><a href="/docs/linux/man/3-erf/">erf</a></b>(3)</p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Steven G. Johnson, http://math.mit.edu/~stevenj, <br/> Massachusetts Institute of Technology, <br/> researched the numerics, and implemented the Faddeeva function.</p>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> reorganized the code into a library, and wrote this man page.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2012 Massachusetts Institute of Technology</p>
<p>Copyright (c) 2013 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
