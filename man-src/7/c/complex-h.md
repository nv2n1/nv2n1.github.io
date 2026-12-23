---
title: "complex.h(7)"
name: "complex-h"
section: "7"
letter: "c"
url: "/docs/linux/man/7-complex-h/"
description: "complex.h – complex arithmetic"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>complex.h – complex arithmetic</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>&lt;complex.h&gt;</i> header shall define the following macros:</p>
<dl> 
<dt>complex</dt> 
<dd>Expands to <b>_Complex</b>.</dd> 
<dt>_Complex_I</dt> 
<dd>Expands to a constant expression of type <b>const float _Complex</b>, with the value of the imaginary unit (that is, a number <i>i</i> such that <i>i</i>2=-1).</dd> 
<dt>imaginary</dt> 
<dd>Expands to <b>_Imaginary</b>.</dd> 
<dt>_Imaginary_I</dt> 
<dd>Expands to a constant expression of type <b>const float _Imaginary</b> with the value of the imaginary unit.</dd> 
<dt>I</dt> 
<dd>Expands to either _Imaginary_I or _Complex_I. If _Imaginary_I is not defined, I expands to _Complex_I.</dd>
</dl>
<p>The macros imaginary and _Imaginary_I shall be defined if and only if the implementation supports imaginary types.</p>
<p>An application may undefine and then, perhaps, redefine the complex, imaginary, and I macros.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>double               cabs(double complex);
float                cabsf(float complex);
long double          cabsl(long double complex);
double complex       cacos(double complex);
float complex        cacosf(float complex);
double complex       cacosh(double complex);
float complex        cacoshf(float complex);
long double complex  cacoshl(long double complex);
long double complex  cacosl(long double complex);
double               carg(double complex);
float                cargf(float complex);
long double          cargl(long double complex);
double complex       casin(double complex);
float complex        casinf(float complex);
double complex       casinh(double complex);
float complex        casinhf(float complex);
long double complex  casinhl(long double complex);
long double complex  casinl(long double complex);
double complex       catan(double complex);
float complex        catanf(float complex);
double complex       catanh(double complex);
float complex        catanhf(float complex);
long double complex  catanhl(long double complex);
long double complex  catanl(long double complex);
double complex       ccos(double complex);
float complex        ccosf(float complex);
double complex       ccosh(double complex);
float complex        ccoshf(float complex);
long double complex  ccoshl(long double complex);
long double complex  ccosl(long double complex);
double complex       cexp(double complex);
float complex        cexpf(float complex);
long double complex  cexpl(long double complex);
double               cimag(double complex);
float                cimagf(float complex);
long double          cimagl(long double complex);
double complex       clog(double complex);
float complex        clogf(float complex);
long double complex  clogl(long double complex);
double complex       conj(double complex);
float complex        conjf(float complex);
long double complex  conjl(long double complex);
double complex       cpow(double complex, double complex);
float complex        cpowf(float complex, float complex);
long double complex  cpowl(long double complex, long double complex);
double complex       cproj(double complex);
float complex        cprojf(float complex);
long double complex  cprojl(long double complex);
double               creal(double complex);
float                crealf(float complex);
long double          creall(long double complex);
double complex       csin(double complex);
float complex        csinf(float complex);
double complex       csinh(double complex);
float complex        csinhf(float complex);
long double complex  csinhl(long double complex);
long double complex  csinl(long double complex);
double complex       csqrt(double complex);
float complex        csqrtf(float complex);
long double complex  csqrtl(long double complex);
double complex       ctan(double complex);
float complex        ctanf(float complex);
double complex       ctanh(double complex);
float complex        ctanhf(float complex);
long double complex  ctanhl(long double complex);
long double complex  ctanl(long double complex);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Values are interpreted as radians, not degrees.</p> <h2>RATIONALE</h2>
<p>The choice of <i>I</i> instead of <i>i</i> for the imaginary unit concedes to the widespread use of the identifier <i>i</i> for other purposes. The application can use a different identifier, say <i>j</i>, for the imaginary unit by following the inclusion of the <i>&lt;complex.h&gt;</i> header with:</p>
 <pre>#undef I
#define j _Imaginary_I</pre> <p>An <i>I</i> suffix to designate imaginary constants is not required, as multiplication by <i>I</i> provides a sufficiently convenient and more generally useful notation for imaginary terms. The corresponding real type for the imaginary unit is <b>float</b>, so that use of <i>I</i> for algorithmic or notational convenience will not result in widening types.</p>
<p>On systems with imaginary types, the application has the ability to control whether use of the macro I introduces an imaginary type, by explicitly defining I to be _Imaginary_I or _Complex_I. Disallowing imaginary types is useful for some applications intended to run on implementations without support for such types.</p>
<p>The macro _Imaginary_I provides a test for whether imaginary types are supported.</p>
<p>The <i>cis</i>() function (<i>cos</i>(<i>x</i>) + <i>I</i>*<i>sin</i>(<i>x</i>)) was considered but rejected because its implementation is easy and straightforward, even though some implementations could compute sine and cosine more efficiently in tandem.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The following function names and the same names suffixed with <i>f</i> or <i>l</i> are reserved for future use, and may be added to the declarations in the <i>&lt;complex.h&gt;</i> header.</p>
 <table> <tr> <td><i>cerf</i>() <i>cerfc</i>() <i>cexp2</i>()</td> <td><i>cexpm1</i>() <i>clog10</i>() <i>clog1p</i>()</td> <td><i>clog2</i>() <i>clgamma</i>() <i>ctgamma</i>()</td> </tr>
</table> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>cabs</i>()</i>, <i><i>cacos</i>()</i>, <i><i>cacosh</i>()</i>, <i><i>carg</i>()</i>, <i><i>casin</i>()</i>, <i><i>casinh</i>()</i>, <i><i>catan</i>()</i>, <i><i>catanh</i>()</i>, <i><i>ccos</i>()</i>, <i><i>ccosh</i>()</i>, <i><i>cexp</i>()</i>, <i><i>cimag</i>()</i>, <i><i>clog</i>()</i>, <i><i>conj</i>()</i>, <i><i>cpow</i>()</i>, <i><i>cproj</i>()</i>, <i><i>creal</i>()</i>, <i><i>csin</i>()</i>, <i><i>csinh</i>()</i>, <i><i>csqrt</i>()</i>, <i><i>ctan</i>()</i>, <i><i>ctanh</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
