---
title: "dsp(3)"
name: "dsp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsp/"
description: "initdp, freedp, dotprod, sumsq, peakval – SIMD-assisted digital signal processing primitives"
---

<p>initdp, freedp, dotprod, sumsq, peakval - SIMD-assisted digital signal processing primitives</p> <h2>SYNOPSIS</h2>
<pre><code>#include "fec.h"
void *initdp(signed short *coeffs,int len);
long dotprod(void *p,signed short *a);
void freedp(void *p);
unsigned long long sumsq(signed short *in,int cnt);
int peakval(signed short *b,int cnt);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide several basic primitives useful in digital signal processing (DSP), especially in modems. The <b>initdp</b>, <b>dotprod</b> and <b>freedp</b> functions implement an integer dot product useful in correlation and filtering operations on signed 16-bit integers. <b>sumsq</b> computes the sum of the squares of an array of signed 16-bit integers, useful for measuring the energy of a signal. <b>peakval</b> returns the absolute value of the largest magitude element in the input array, useful for scaling a signal's amplitude.</p>
<p>Each function uses IA32 or PowerPC Altivec instructions when available; otherwise, a portable C version is used.</p>
 <h2>USAGE</h2>
<p>To create a FIR filter or correlator, call <b>initdp</b> with the coefficients in <b>coeff</b> and their number in <b>len</b>. This creates the appropriate data structures and returns a handle.</p>
<p>To compute a dot product, pass the handle from <b>initdp</b> and the input array to <b>dotprod</b>. No length field is needed as the number of samples will be taken from the <b>len</b> parameter originally given to <b>initdp</b>. There must be at least as many samples in the input array as there were coefficients passed to <b>initdp</b>.</p>
<p>When the filter or correlator is no longer needed, the data structures may be freed by passing the handle to <b>freedp</b>.</p>
<p>The user is responsible for scaling the inputs to <b>initdp</b> and <b>dotprod</b>, as the 32-bit result from <b>dotprod</b> will silently wrap around in the event of overflow.</p>
<p>To compute the sum of the squares of an array of signed 16-bit integers, use sumsq. This returns a 64 bit sum.</p>
<p><b>peakval</b> computes the absolute value of each 16-bit element in the input array and returns the largest.</p>
 <h2>RETURN VALUES</h2>
<p><b>initdp</b> returns a handle that points to a control block, or NULL in the event of an error (such as a memory allocation failure). <b>sumsq</b> and <b>peakval</b> have no error returns.</p>
 <h2>AUTHOR and COPYRIGHT</h2>
<p>Phil Karn, KA9Q (karn@ka9q.net)</p>
