---
title: "cdawson(3)"
name: "cdawson"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdawson/"
description: "cdawson, dawson – Dawson's integral"
---

<p>cdawson, dawson – Dawson's integral</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double _Complex cdawson ( double _Complex z );
double dawson ( double x );</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>cdawson</b> returns Dawson's integral D(z) = exp(-z^2) integral from 0 to z exp(t^2) dt = sqrt(pi)/2 * exp(-z^2) * erfi(z).</p>
<p>For function <b>dawson</b> takes a real argument x, and returns the real result D(x).</p> <h2>SEE ALSO</h2>
<p>The computation of D(z) is based on Faddeeva's function <b>w_of_z</b>(3); to compute D(x), the imaginary part <b>im_w_of_x</b>(3) is used.</p>
<p>Other complex error functions: <b>w_of_z</b>(3), <b>voigt</b>(3), <b><a href="/docs/linux/man/3-cerf/">cerf</a></b>(3), <b>erfcx</b>(3), <b>erfi</b>(3).</p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Steven G. Johnson, http://math.mit.edu/~stevenj, <br/> Massachusetts Institute of Technology, <br/> researched the numerics, and implemented the Faddeeva function.</p>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> reorganized the code into a library, and wrote this man page.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2012 Massachusetts Institute of Technology</p>
<p>Copyright (c) 2013 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
