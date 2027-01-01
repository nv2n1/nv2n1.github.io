---
title: "voigt_hwhm(3)"
name: "voigt_hwhm"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voigt_hwhm/"
description: "voigt_hwhm – Half width at half maximum of Voigt's function"
---

<p>voigt_hwhm – Half width at half maximum of Voigt's function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double voigt_hwhm ( double sigma, double gamma );</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>voigt_hwhm</b> returns the half width at half maximum of the function <b>voigt</b>.</p>
<p>The function <b>voigt</b> returns Voigt's convolution</p>

<pre>  voigt(x,sigma,gamma) = integral G(t,sigma) L(x-t,gamma) dt
</pre>
<p>of a Gaussian</p>

<pre>  G(x,sigma) = 1/sqrt(2*pi)/|sigma| * exp(-x^2/2/sigma^2)
</pre>
<p>and a Lorentzian</p>

<pre>  L(x,gamma) = |gamma| / pi / ( x^2 + gamma^2 ),
</pre>
<p>with the integral extending from -infinity to +infinity.</p> <h2>SEE ALSO</h2>
<p><b>voigt(3)</b></p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> based on the w_of_z implementation by Steven G. Johnson, http://math.mit.edu/~stevenj, Massachusetts Institute of Technology.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2018 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
