---
title: "la_lin_berr(3)"
name: "la_lin_berr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_lin_berr/"
description: "la_lin_berr – la_lin_berr: backward error"
---

<p>la_lin_berr – la_lin_berr: backward error</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cla_lin_berr (n, nz, nrhs, res, ayb, berr) CLA_LIN_BERR computes a component-wise relative backward error. subroutine dla_lin_berr (n, nz, nrhs, res, ayb, berr) DLA_LIN_BERR computes a component-wise relative backward error. subroutine sla_lin_berr (n, nz, nrhs, res, ayb, berr) SLA_LIN_BERR computes a component-wise relative backward error. subroutine zla_lin_berr (n, nz, nrhs, res, ayb, berr) ZLA_LIN_BERR computes a component-wise relative backward error.</p> <h2>Function Documentation</h2> <h3>subroutine cla_lin_berr (integer n, integer nz, integer nrhs, complex, dimension( n, nrhs ) res, real, dimension( n, nrhs ) ayb, real, dimension( nrhs ) berr)</h3>
<p><b>CLA_LIN_BERR</b> computes a component-wise relative backward error.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_LIN_BERR computes componentwise relative backward error from
!&gt;    the formula
!&gt;        max(i) ( abs(R(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;    where abs(Z) is the componentwise absolute value of the matrix
!&gt;    or vector Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NZ</i></p>

<pre>!&gt;          NZ is INTEGER
!&gt;     We add (NZ+1)*SLAMCH( 'Safe minimum' ) to R(i) in the numerator to
!&gt;     guard against spuriously zero residuals. Default value is N.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices AYB, RES, and BERR.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is COMPLEX array, dimension (N,NRHS)
!&gt;     The residual matrix, i.e., the matrix R in the relative backward
!&gt;     error formula above.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is REAL array, dimension (N, NRHS)
!&gt;     The denominator in the relative backward error formula above, i.e.,
!&gt;     the matrix abs(op(A_s))*abs(Y) + abs(B_s). The matrices A, Y, and B
!&gt;     are from iterative refinement (see cla_gerfsx_extended.f).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;     The componentwise relative backward error from the formula above.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dla_lin_berr (integer n, integer nz, integer nrhs, double precision, dimension( n, nrhs ) res, double precision, dimension( n, nrhs ) ayb, double precision, dimension( nrhs ) berr)</h3>
<p><b>DLA_LIN_BERR</b> computes a component-wise relative backward error.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLA_LIN_BERR computes component-wise relative backward error from
!&gt;    the formula
!&gt;        max(i) ( abs(R(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;    where abs(Z) is the component-wise absolute value of the matrix
!&gt;    or vector Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NZ</i></p>

<pre>!&gt;          NZ is INTEGER
!&gt;     We add (NZ+1)*SLAMCH( 'Safe minimum' ) to R(i) in the numerator to
!&gt;     guard against spuriously zero residuals. Default value is N.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices AYB, RES, and BERR.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is DOUBLE PRECISION array, dimension (N,NRHS)
!&gt;     The residual matrix, i.e., the matrix R in the relative backward
!&gt;     error formula above.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is DOUBLE PRECISION array, dimension (N, NRHS)
!&gt;     The denominator in the relative backward error formula above, i.e.,
!&gt;     the matrix abs(op(A_s))*abs(Y) + abs(B_s). The matrices A, Y, and B
!&gt;     are from iterative refinement (see dla_gerfsx_extended.f).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     The component-wise relative backward error from the formula above.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sla_lin_berr (integer n, integer nz, integer nrhs, real, dimension( n, nrhs ) res, real, dimension( n, nrhs ) ayb, real, dimension( nrhs ) berr)</h3>
<p><b>SLA_LIN_BERR</b> computes a component-wise relative backward error.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLA_LIN_BERR computes componentwise relative backward error from
!&gt;    the formula
!&gt;        max(i) ( abs(R(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;    where abs(Z) is the componentwise absolute value of the matrix
!&gt;    or vector Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NZ</i></p>

<pre>!&gt;          NZ is INTEGER
!&gt;     We add (NZ+1)*SLAMCH( 'Safe minimum' ) to R(i) in the numerator to
!&gt;     guard against spuriously zero residuals. Default value is N.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices AYB, RES, and BERR.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is REAL array, dimension (N,NRHS)
!&gt;     The residual matrix, i.e., the matrix R in the relative backward
!&gt;     error formula above.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is REAL array, dimension (N, NRHS)
!&gt;     The denominator in the relative backward error formula above, i.e.,
!&gt;     the matrix abs(op(A_s))*abs(Y) + abs(B_s). The matrices A, Y, and B
!&gt;     are from iterative refinement (see sla_gerfsx_extended.f).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;     The componentwise relative backward error from the formula above.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zla_lin_berr (integer n, integer nz, integer nrhs, complex*16, dimension( n, nrhs ) res, double precision, dimension( n, nrhs ) ayb, double precision, dimension( nrhs ) berr)</h3>
<p><b>ZLA_LIN_BERR</b> computes a component-wise relative backward error.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_LIN_BERR computes componentwise relative backward error from
!&gt;    the formula
!&gt;        max(i) ( abs(R(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;    where abs(Z) is the componentwise absolute value of the matrix
!&gt;    or vector Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NZ</i></p>

<pre>!&gt;          NZ is INTEGER
!&gt;     We add (NZ+1)*SLAMCH( 'Safe minimum' ) to R(i) in the numerator to
!&gt;     guard against spuriously zero residuals. Default value is N.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices AYB, RES, and BERR.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is COMPLEX*16 array, dimension (N,NRHS)
!&gt;     The residual matrix, i.e., the matrix R in the relative backward
!&gt;     error formula above.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is DOUBLE PRECISION array, dimension (N, NRHS)
!&gt;     The denominator in the relative backward error formula above, i.e.,
!&gt;     the matrix abs(op(A_s))*abs(Y) + abs(B_s). The matrices A, Y, and B
!&gt;     are from iterative refinement (see zla_gerfsx_extended.f).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     The componentwise relative backward error from the formula above.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
