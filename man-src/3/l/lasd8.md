---
title: "lasd8(3)"
name: "lasd8"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd8/"
description: "lasd8 – lasd8: D&C step: secular equation"
---

<p>lasd8 – lasd8: D&amp;C step: secular equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd8 (icompq, k, d, z, vf, vl, difl, difr, lddifr, dsigma, work, info) DLASD8 finds the square roots of the roots of the secular equation, and stores, for each element in D, the distance to its two nearest poles. Used by sbdsdc. subroutine slasd8 (icompq, k, d, z, vf, vl, difl, difr, lddifr, dsigma, work, info) SLASD8 finds the square roots of the roots of the secular equation, and stores, for each element in D, the distance to its two nearest poles. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd8 (integer icompq, integer k, double precision, dimension( * ) d, double precision, dimension( * ) z, double precision, dimension( * ) vf, double precision, dimension( * ) vl, double precision, dimension( * ) difl, double precision, dimension( lddifr, * ) difr, integer lddifr, double precision, dimension( * ) dsigma, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLASD8</b> finds the square roots of the roots of the secular equation, and stores, for each element in D, the distance to its two nearest poles. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASD8 finds the square roots of the roots of the secular equation,
!&gt; as defined by the values in DSIGMA and Z. It makes the appropriate
!&gt; calls to DLASD4, and stores, for each  element in D, the distance
!&gt; to its two nearest poles (elements in DSIGMA). It also updates
!&gt; the arrays VF and VL, the first and last components of all the
!&gt; right singular vectors of the original bidiagonal matrix.
!&gt;
!&gt; DLASD8 is called from DLASD6.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          Specifies whether singular vectors are to be computed in
!&gt;          factored form in the calling routine:
!&gt;          = 0: Compute singular values only.
!&gt;          = 1: Compute singular vectors in factored form as well.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of terms in the rational function to be solved
!&gt;          by DLASD4.  K &gt;= 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension ( K )
!&gt;          On output, D contains the updated singular values.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( K )
!&gt;          On entry, the first K elements of this array contain the
!&gt;          components of the deflation-adjusted updating row vector.
!&gt;          On exit, Z is updated.
!&gt; </pre>
<p><i>VF</i></p>

<pre>!&gt;          VF is DOUBLE PRECISION array, dimension ( K )
!&gt;          On entry, VF contains  information passed through DBEDE8.
!&gt;          On exit, VF contains the first K components of the first
!&gt;          components of all right singular vectors of the bidiagonal
!&gt;          matrix.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension ( K )
!&gt;          On entry, VL contains  information passed through DBEDE8.
!&gt;          On exit, VL contains the first K components of the last
!&gt;          components of all right singular vectors of the bidiagonal
!&gt;          matrix.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is DOUBLE PRECISION array, dimension ( K )
!&gt;          On exit, DIFL(I) = D(I) - DSIGMA(I).
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is DOUBLE PRECISION array,
!&gt;                   dimension ( LDDIFR, 2 ) if ICOMPQ = 1 and
!&gt;                   dimension ( K ) if ICOMPQ = 0.
!&gt;          On exit, DIFR(I,1) = D(I) - DSIGMA(I+1), DIFR(K,1) is not
!&gt;          defined and will not be referenced.
!&gt;
!&gt;          If ICOMPQ = 1, DIFR(1:K,2) is an array containing the
!&gt;          normalizing factors for the right singular vector matrix.
!&gt; </pre>
<p><i>LDDIFR</i></p>

<pre>!&gt;          LDDIFR is INTEGER
!&gt;          The leading dimension of DIFR, must be at least K.
!&gt; </pre>
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is DOUBLE PRECISION array, dimension ( K )
!&gt;          On entry, the first K elements of this array contain the old
!&gt;          roots of the deflated updating problem.  These are the poles
!&gt;          of the secular equation.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*K)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, a singular value did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd8 (integer icompq, integer k, real, dimension( * ) d, real, dimension( * ) z, real, dimension( * ) vf, real, dimension( * ) vl, real, dimension( * ) difl, real, dimension( lddifr, * ) difr, integer lddifr, real, dimension( * ) dsigma, real, dimension( * ) work, integer info)</h3>
<p><b>SLASD8</b> finds the square roots of the roots of the secular equation, and stores, for each element in D, the distance to its two nearest poles. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASD8 finds the square roots of the roots of the secular equation,
!&gt; as defined by the values in DSIGMA and Z. It makes the appropriate
!&gt; calls to SLASD4, and stores, for each  element in D, the distance
!&gt; to its two nearest poles (elements in DSIGMA). It also updates
!&gt; the arrays VF and VL, the first and last components of all the
!&gt; right singular vectors of the original bidiagonal matrix.
!&gt;
!&gt; SLASD8 is called from SLASD6.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          Specifies whether singular vectors are to be computed in
!&gt;          factored form in the calling routine:
!&gt;          = 0: Compute singular values only.
!&gt;          = 1: Compute singular vectors in factored form as well.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number of terms in the rational function to be solved
!&gt;          by SLASD4.  K &gt;= 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension ( K )
!&gt;          On output, D contains the updated singular values.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( K )
!&gt;          On entry, the first K elements of this array contain the
!&gt;          components of the deflation-adjusted updating row vector.
!&gt;          On exit, Z is updated.
!&gt; </pre>
<p><i>VF</i></p>

<pre>!&gt;          VF is REAL array, dimension ( K )
!&gt;          On entry, VF contains  information passed through DBEDE8.
!&gt;          On exit, VF contains the first K components of the first
!&gt;          components of all right singular vectors of the bidiagonal
!&gt;          matrix.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension ( K )
!&gt;          On entry, VL contains  information passed through DBEDE8.
!&gt;          On exit, VL contains the first K components of the last
!&gt;          components of all right singular vectors of the bidiagonal
!&gt;          matrix.
!&gt; </pre>
<p><i>DIFL</i></p>

<pre>!&gt;          DIFL is REAL array, dimension ( K )
!&gt;          On exit, DIFL(I) = D(I) - DSIGMA(I).
!&gt; </pre>
<p><i>DIFR</i></p>

<pre>!&gt;          DIFR is REAL array,
!&gt;                   dimension ( LDDIFR, 2 ) if ICOMPQ = 1 and
!&gt;                   dimension ( K ) if ICOMPQ = 0.
!&gt;          On exit, DIFR(I,1) = D(I) - DSIGMA(I+1), DIFR(K,1) is not
!&gt;          defined and will not be referenced.
!&gt;
!&gt;          If ICOMPQ = 1, DIFR(1:K,2) is an array containing the
!&gt;          normalizing factors for the right singular vector matrix.
!&gt; </pre>
<p><i>LDDIFR</i></p>

<pre>!&gt;          LDDIFR is INTEGER
!&gt;          The leading dimension of DIFR, must be at least K.
!&gt; </pre>
<p><i>DSIGMA</i></p>

<pre>!&gt;          DSIGMA is REAL array, dimension ( K )
!&gt;          On entry, the first K elements of this array contain the old
!&gt;          roots of the deflated updating problem.  These are the poles
!&gt;          of the secular equation.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (3*K)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, a singular value did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
