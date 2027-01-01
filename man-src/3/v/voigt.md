---
title: "voigt(3)"
name: "voigt"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voigt/"
description: "voigt – Voigt's function, convolution of Gaussian and Lorentzian"
---

<p>voigt – Voigt's function, convolution of Gaussian and Lorentzian</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double voigt ( double x, double sigma, double gamma );</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>voigt</b> returns Voigt's convolution</p>

<pre>  voigt(x,sigma,gamma) = integral G(t,sigma) L(x-t,gamma) dt
</pre>
<p>of a Gaussian</p>

<pre>  G(x,sigma) = 1/sqrt(2*pi)/|sigma| * exp(-x^2/2/sigma^2)
</pre>
<p>and a Lorentzian</p>

<pre>  L(x,gamma) = |gamma| / pi / ( x^2 + gamma^2 ),
</pre>
<p>with the integral extending from -infinity to +infinity.</p>
<p>If sigma=0, L(x,gamma) is returned. Conversely, if gamma=0, G(x,sigma) is returned.</p>
<p>If sigma=gamma=0, the return value is Inf for x=0, and 0 for all other x. It is advisable to test input arguments to exclude this irregular case.</p> <h2>REFERENCES</h2>
<p>Formula (7.4.13) in Abramowitz &amp; Stegun (1964) relates Voigt's convolution integral to Faddeeva's function <b>w_of_z</b>, upon which this implementation is based:</p>

<pre>   voigt(x,sigma,gamma) = Re[w(z)] / sqrt(2*pi) / |sigma|
</pre>
<p>with</p>

<pre>   z = (x+i*|gamma|) / sqrt(2) / |sigma|.
</pre> <h2>SEE ALSO</h2>
<p><b>voigt_hwhm(3)</b></p>
<p>Related complex error functions: <b>w_of_z(3)</b>, <b><a href="/docs/linux/man/3-dawson/">dawson</a>(3)</b>, <b><a href="/docs/linux/man/3-cerf/">cerf</a>(3)</b>, <b><a href="/docs/linux/man/3-erfcx/">erfcx</a>(3)</b>, <b><a href="/docs/linux/man/3-erfi/">erfi</a>(3)</b>.</p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> based on the w_of_z implementation by Steven G. Johnson, http://math.mit.edu/~stevenj, Massachusetts Institute of Technology.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2013 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
