---
title: "ms_genfactmult(3)"
name: "ms_genfactmult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_genfactmult/"
description: "ms_genfactmult – Generate SEED sample rate factor and multiplier"
---

<p>ms_genfactmult – Generate SEED sample rate factor and multiplier</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_genfactmult ( double samprate, int16_t *factor,
                      int16_t *multiplier );
int  ms_ratapprox ( double real, int *num, int *den,
                    int maxval, double precision );</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_genfactmult</b> generates an appropriate SEED sample rate <i>factor</i> and <i>multiplier</i> pair from a double precision sample rate. If <i>samprate</i> is positive it is expected to represent a rate in samples/second, if negative is is expected to represent a period in seconds/sample.</p>
<p>Non-integer sample rates and periods are supported between 32767.0 and 1/32767.0. An error will be returned for non-integer rates and periods outside this range.</p>
<p>Integer sample rates and periods are supported between 1 and the maximum possible value (32767 * 32767). Values from 1 to 32767 are represented directly. Values larger than 32767 are factored and represented exactly when possible and approximated otherwise, with the discrepency becoming larger as the values reach the maximum possible value.</p>
<p>The factor and multiplier are int16_t because that is the integer size needed for the fixed section of the SEED data header.</p>
<p><b>ms_ratapprox</b> finds an approximate rational number for a real through continued fraction expansion. Given a double precision <i>real</i> the routine tries to find a rational in numerator (<i>num</i>) and denominator (<i>den</i>) form whose absolute values are not larger than <i>maxval</i> while trying to reach a specified <i>precision</i>.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_genfactmult</b> returns 0 on success and -1 when value is outside of the supported range or error.</p>
<p><b>ms_ratapprox</b> returns the number of iterations performed.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
