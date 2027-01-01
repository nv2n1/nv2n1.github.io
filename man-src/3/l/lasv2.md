---
title: "lasv2(3)"
name: "lasv2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasv2/"
description: "lasv2 – lasv2: 2x2 triangular SVD"
---

<p>lasv2 – lasv2: 2x2 triangular SVD</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasv2 (f, g, h, ssmin, ssmax, snr, csr, snl, csl) DLASV2 computes the singular value decomposition of a 2-by-2 triangular matrix. subroutine slasv2 (f, g, h, ssmin, ssmax, snr, csr, snl, csl) SLASV2 computes the singular value decomposition of a 2-by-2 triangular matrix.</p> <h2>Function Documentation</h2> <h3>subroutine dlasv2 (double precision f, double precision g, double precision h, double precision ssmin, double precision ssmax, double precision snr, double precision csr, double precision snl, double precision csl)</h3>
<p><b>DLASV2</b> computes the singular value decomposition of a 2-by-2 triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASV2 computes the singular value decomposition of a 2-by-2
!&gt; triangular matrix
!&gt;    [  F   G  ]
!&gt;    [  0   H  ].
!&gt; On return, abs(SSMAX) is the larger singular value, abs(SSMIN) is the
!&gt; smaller singular value, and (CSL,SNL) and (CSR,SNR) are the left and
!&gt; right singular vectors for abs(SSMAX), giving the decomposition
!&gt;
!&gt;    [ CSL  SNL ] [  F   G  ] [ CSR -SNR ]  =  [ SSMAX   0   ]
!&gt;    [-SNL  CSL ] [  0   H  ] [ SNR  CSR ]     [  0    SSMIN ].
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is DOUBLE PRECISION
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is DOUBLE PRECISION
!&gt;          The (1,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is DOUBLE PRECISION
!&gt;          abs(SSMIN) is the smaller singular value.
!&gt; </pre>
<p><i>SSMAX</i></p>

<pre>!&gt;          SSMAX is DOUBLE PRECISION
!&gt;          abs(SSMAX) is the larger singular value.
!&gt; </pre>
<p><i>SNL</i></p>

<pre>!&gt;          SNL is DOUBLE PRECISION
!&gt; </pre>
<p><i>CSL</i></p>

<pre>!&gt;          CSL is DOUBLE PRECISION
!&gt;          The vector (CSL, SNL) is a unit left singular vector for the
!&gt;          singular value abs(SSMAX).
!&gt; </pre>
<p><i>SNR</i></p>

<pre>!&gt;          SNR is DOUBLE PRECISION
!&gt; </pre>
<p><i>CSR</i></p>

<pre>!&gt;          CSR is DOUBLE PRECISION
!&gt;          The vector (CSR, SNR) is a unit right singular vector for the
!&gt;          singular value abs(SSMAX).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Any input parameter may be aliased with any output parameter.
!&gt;
!&gt;  Barring over/underflow and assuming a guard digit in subtraction, all
!&gt;  output quantities are correct to within a few units in the last
!&gt;  place (ulps).
!&gt;
!&gt;  In IEEE arithmetic, the code works correctly if one matrix element is
!&gt;  infinite.
!&gt;
!&gt;  Overflow will not occur unless the largest singular value itself
!&gt;  overflows or is within a few ulps of overflow.
!&gt;
!&gt;  Underflow is harmless if underflow is gradual. Otherwise, results
!&gt;  may correspond to a matrix modified by perturbations of size near
!&gt;  the underflow threshold.
!&gt; </pre> <h3>subroutine slasv2 (real f, real g, real h, real ssmin, real ssmax, real snr, real csr, real snl, real csl)</h3>
<p><b>SLASV2</b> computes the singular value decomposition of a 2-by-2 triangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASV2 computes the singular value decomposition of a 2-by-2
!&gt; triangular matrix
!&gt;    [  F   G  ]
!&gt;    [  0   H  ].
!&gt; On return, abs(SSMAX) is the larger singular value, abs(SSMIN) is the
!&gt; smaller singular value, and (CSL,SNL) and (CSR,SNR) are the left and
!&gt; right singular vectors for abs(SSMAX), giving the decomposition
!&gt;
!&gt;    [ CSL  SNL ] [  F   G  ] [ CSR -SNR ]  =  [ SSMAX   0   ]
!&gt;    [-SNL  CSL ] [  0   H  ] [ SNR  CSR ]     [  0    SSMIN ].
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is REAL
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL
!&gt;          The (1,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is REAL
!&gt;          abs(SSMIN) is the smaller singular value.
!&gt; </pre>
<p><i>SSMAX</i></p>

<pre>!&gt;          SSMAX is REAL
!&gt;          abs(SSMAX) is the larger singular value.
!&gt; </pre>
<p><i>SNL</i></p>

<pre>!&gt;          SNL is REAL
!&gt; </pre>
<p><i>CSL</i></p>

<pre>!&gt;          CSL is REAL
!&gt;          The vector (CSL, SNL) is a unit left singular vector for the
!&gt;          singular value abs(SSMAX).
!&gt; </pre>
<p><i>SNR</i></p>

<pre>!&gt;          SNR is REAL
!&gt; </pre>
<p><i>CSR</i></p>

<pre>!&gt;          CSR is REAL
!&gt;          The vector (CSR, SNR) is a unit right singular vector for the
!&gt;          singular value abs(SSMAX).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Any input parameter may be aliased with any output parameter.
!&gt;
!&gt;  Barring over/underflow and assuming a guard digit in subtraction, all
!&gt;  output quantities are correct to within a few units in the last
!&gt;  place (ulps).
!&gt;
!&gt;  In IEEE arithmetic, the code works correctly if one matrix element is
!&gt;  infinite.
!&gt;
!&gt;  Overflow will not occur unless the largest singular value itself
!&gt;  overflows or is within a few ulps of overflow.
!&gt;
!&gt;  Underflow is harmless if underflow is gradual. Otherwise, results
!&gt;  may correspond to a matrix modified by perturbations of size near
!&gt;  the underflow threshold.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
