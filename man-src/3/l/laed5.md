---
title: "laed5(3)"
name: "laed5"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed5/"
description: "laed5 – laed5: D&C step: secular equation, 2x2"
---

<p>laed5 – laed5: D&amp;C step: secular equation, 2x2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaed5 (i, d, z, delta, rho, dlam) DLAED5 used by DSTEDC. Solves the 2-by-2 secular equation. subroutine slaed5 (i, d, z, delta, rho, dlam) SLAED5 used by SSTEDC. Solves the 2-by-2 secular equation.</p> <h2>Function Documentation</h2> <h3>subroutine dlaed5 (integer i, double precision, dimension( 2 ) d, double precision, dimension( 2 ) z, double precision, dimension( 2 ) delta, double precision rho, double precision dlam)</h3>
<p><b>DLAED5</b> used by DSTEDC. Solves the 2-by-2 secular equation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine computes the I-th eigenvalue of a symmetric rank-one
!&gt; modification of a 2-by-2 diagonal matrix
!&gt;
!&gt;            diag( D )  +  RHO * Z * transpose(Z) .
!&gt;
!&gt; The diagonal elements in the array D are assumed to satisfy
!&gt;
!&gt;            D(i) &lt; D(j)  for  i &lt; j .
!&gt;
!&gt; We also assume RHO &gt; 0 and that the Euclidean norm of the vector
!&gt; Z is one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>I</i></p>
<pre>!&gt;          I is INTEGER
!&gt;         The index of the eigenvalue to be computed.  I = 1 or I = 2.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (2)
!&gt;         The original eigenvalues.  We assume D(1) &lt; D(2).
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (2)
!&gt;         The components of the updating vector.
!&gt; </pre>
<p><i>DELTA</i></p>

<pre>!&gt;          DELTA is DOUBLE PRECISION array, dimension (2)
!&gt;         The vector DELTA contains the information necessary
!&gt;         to construct the eigenvectors.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         The scalar in the symmetric updating formula.
!&gt; </pre>
<p><i>DLAM</i></p>

<pre>!&gt;          DLAM is DOUBLE PRECISION
!&gt;         The computed lambda_I, the I-th updated eigenvalue.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaed5 (integer i, real, dimension( 2 ) d, real, dimension( 2 ) z, real, dimension( 2 ) delta, real rho, real dlam)</h3>
<p><b>SLAED5</b> used by SSTEDC. Solves the 2-by-2 secular equation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine computes the I-th eigenvalue of a symmetric rank-one
!&gt; modification of a 2-by-2 diagonal matrix
!&gt;
!&gt;            diag( D )  +  RHO * Z * transpose(Z) .
!&gt;
!&gt; The diagonal elements in the array D are assumed to satisfy
!&gt;
!&gt;            D(i) &lt; D(j)  for  i &lt; j .
!&gt;
!&gt; We also assume RHO &gt; 0 and that the Euclidean norm of the vector
!&gt; Z is one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>I</i></p>
<pre>!&gt;          I is INTEGER
!&gt;         The index of the eigenvalue to be computed.  I = 1 or I = 2.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (2)
!&gt;         The original eigenvalues.  We assume D(1) &lt; D(2).
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (2)
!&gt;         The components of the updating vector.
!&gt; </pre>
<p><i>DELTA</i></p>

<pre>!&gt;          DELTA is REAL array, dimension (2)
!&gt;         The vector DELTA contains the information necessary
!&gt;         to construct the eigenvectors.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         The scalar in the symmetric updating formula.
!&gt; </pre>
<p><i>DLAM</i></p>

<pre>!&gt;          DLAM is REAL
!&gt;         The computed lambda_I, the I-th updated eigenvalue.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
