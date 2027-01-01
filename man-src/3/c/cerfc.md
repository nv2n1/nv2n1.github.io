---

title: "cerfc(3)"
name: "cerfc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cerfc/"
description: "cerf, cerfc – complex error functions"
---

<p>cerf, cerfc – complex error functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cerf.h&gt;
double _Complex cerf ( double _Complex z );
double _Complex cerfc ( double _Complex z );</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>cerf</b> is the complex version of the error function: erf(z) = 2/sqrt(pi) * integral from 0 to z of exp(-t*t) dt.</p>
<p>The complementary complex error function <b>cerfc</b> is defined as erfc(z) = 1-cerf(z).</p> <h2>SEE ALSO</h2>
<p>The computations are based on Faddeeva's function <b>w_of_z(3)</b>.</p>
<p>Other complex error functions in libcerf: <b>w_of_z</b>(3), <b>dawson</b>(3), <b>voigt</b>(3), <b>erfcx</b>(3), <b>erfi</b>(3).</p>
<p>The real error function comes with recent versions of glibc, as requested by the C99 standard: <b><a href="/docs/linux/man/3-erf/">erf</a></b>(3)</p>
<p>Homepage: http://apps.jcns.fz-juelich.de/libcerf</p> <h2>AUTHORS</h2>
<p>Steven G. Johnson, http://math.mit.edu/~stevenj, <br/> Massachusetts Institute of Technology, <br/> researched the numerics, and implemented the Faddeeva function.</p>
<p>Joachim Wuttke &lt;j.wuttke@fz-juelich.de&gt;, Forschungszentrum Juelich, <br/> reorganized the code into a library, and wrote this man page.</p>
<p>Please report bugs to the authors.</p> <h2>COPYING</h2>
<p>Copyright (c) 2012 Massachusetts Institute of Technology</p>
<p>Copyright (c) 2013 Forschungszentrum Juelich GmbH</p>
<p>Software: MIT License.</p>
<p>This documentation: Creative Commons Attribution Share Alike.</p>
