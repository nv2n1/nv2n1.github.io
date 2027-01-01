---
title: "cerfi(3)"
name: "cerfi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cerfi/"
description: "cerfi, erfi – imaginary error function"
---

<p>cerfi, erfi – imaginary error function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double _Complex cerfi ( double _Complex z );
double erfi ( double x );</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>cerfi</b> returns an error function rotated in the complex plane, erfi(z) = -i erf(iz).</p>
<p>The function <b>erfi</b> takes a real argument and returns a real result.</p> <h2>SEE ALSO</h2>
<p>The implementation of <b>cerfi</b> and <b>erfi</b> is trivially based on the functions <b><a href="/docs/linux/man/3-cerf/">cerf</a></b>(3) and <b>im_w_of_x</b>(3).</p>
<p>Other complex error functions in libcerf: <b>dawson</b>(3), <b>erfcx</b>(3), <b>voigt</b>(3), <b>w_of_z</b>(3).</p>
<p>The real error function comes with recent versions of glibc, as requested by the C99 standard: <b><a href="/docs/linux/man/3-erf/">erf</a></b>(3).</p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Steven G. Johnson, http://math.mit.edu/~stevenj, <br/> Massachusetts Institute of Technology, <br/> researched the numerics, and implemented the Faddeeva function.</p>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> reorganized the code into a library, and wrote this man page.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2012 Massachusetts Institute of Technology</p>
<p>Copyright (c) 2013 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
