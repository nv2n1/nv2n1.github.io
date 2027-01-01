---
title: "lasd4(3)"
name: "lasd4"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasd4/"
description: "lasd4 – lasd4: D&C step: secular equation nonlinear solver"
---

<p>lasd4 – lasd4: D&amp;C step: secular equation nonlinear solver</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasd4 (n, i, d, z, delta, rho, sigma, work, info) DLASD4 computes the square root of the i-th updated eigenvalue of a positive symmetric rank-one modification to a positive diagonal matrix. Used by dbdsdc. subroutine slasd4 (n, i, d, z, delta, rho, sigma, work, info) SLASD4 computes the square root of the i-th updated eigenvalue of a positive symmetric rank-one modification to a positive diagonal matrix. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasd4 (integer n, integer i, double precision, dimension( * ) d, double precision, dimension( * ) z, double precision, dimension( * ) delta, double precision rho, double precision sigma, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLASD4</b> computes the square root of the i-th updated eigenvalue of a positive symmetric rank-one modification to a positive diagonal matrix. Used by dbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine computes the square root of the I-th updated
!&gt; eigenvalue of a positive symmetric rank-one modification to
!&gt; a positive diagonal matrix whose entries are given as the squares
!&gt; of the corresponding entries in the array d, and that
!&gt;
!&gt;        0 &lt;= D(i) &lt; D(j)  for  i &lt; j
!&gt;
!&gt; and that RHO &gt; 0. This is arranged by the calling routine, and is
!&gt; no loss in generality.  The rank-one modified system is thus
!&gt;
!&gt;        diag( D ) * diag( D ) +  RHO * Z * Z_transpose.
!&gt;
!&gt; where we assume the Euclidean norm of Z is 1.
!&gt;
!&gt; The method consists of approximating the rational functions in the
!&gt; secular equation by simpler interpolating rational functions.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The length of all arrays.
!&gt; </pre>
<p><i>I</i></p>

<pre>!&gt;          I is INTEGER
!&gt;         The index of the eigenvalue to be computed.  1 &lt;= I &lt;= N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension ( N )
!&gt;         The original eigenvalues.  It is assumed that they are in
!&gt;         order, 0 &lt;= D(I) &lt; D(J)  for I &lt; J.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( N )
!&gt;         The components of the updating vector.
!&gt; </pre>
<p><i>DELTA</i></p>

<pre>!&gt;          DELTA is DOUBLE PRECISION array, dimension ( N )
!&gt;         If N .ne. 1, DELTA contains (D(j) - sigma_I) in its  j-th
!&gt;         component.  If N = 1, then DELTA(1) = 1.  The vector DELTA
!&gt;         contains the information necessary to construct the
!&gt;         (singular) eigenvectors.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         The scalar in the symmetric updating formula.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is DOUBLE PRECISION
!&gt;         The computed sigma_I, the I-th updated eigenvalue.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension ( N )
!&gt;         If N .ne. 1, WORK contains (D(j) + sigma_I) in its  j-th
!&gt;         component.  If N = 1, then WORK( 1 ) = 1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit
!&gt;         &gt; 0:  if INFO = 1, the updating process failed.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  Logical variable ORGATI (origin-at-i?) is used for distinguishing
!&gt;  whether D(i) or D(i+1) is treated as the origin.
!&gt;
!&gt;            ORGATI = .true.    origin at i
!&gt;            ORGATI = .false.   origin at i+1
!&gt;
!&gt;  Logical variable SWTCH3 (switch-for-3-poles?) is for noting
!&gt;  if we are working with THREE poles!
!&gt;
!&gt;  MAXIT is the maximum number of iterations allowed for each
!&gt;  eigenvalue.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasd4 (integer n, integer i, real, dimension( * ) d, real, dimension( * ) z, real, dimension( * ) delta, real rho, real sigma, real, dimension( * ) work, integer info)</h3>
<p><b>SLASD4</b> computes the square root of the i-th updated eigenvalue of a positive symmetric rank-one modification to a positive diagonal matrix. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine computes the square root of the I-th updated
!&gt; eigenvalue of a positive symmetric rank-one modification to
!&gt; a positive diagonal matrix whose entries are given as the squares
!&gt; of the corresponding entries in the array d, and that
!&gt;
!&gt;        0 &lt;= D(i) &lt; D(j)  for  i &lt; j
!&gt;
!&gt; and that RHO &gt; 0. This is arranged by the calling routine, and is
!&gt; no loss in generality.  The rank-one modified system is thus
!&gt;
!&gt;        diag( D ) * diag( D ) +  RHO * Z * Z_transpose.
!&gt;
!&gt; where we assume the Euclidean norm of Z is 1.
!&gt;
!&gt; The method consists of approximating the rational functions in the
!&gt; secular equation by simpler interpolating rational functions.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The length of all arrays.
!&gt; </pre>
<p><i>I</i></p>

<pre>!&gt;          I is INTEGER
!&gt;         The index of the eigenvalue to be computed.  1 &lt;= I &lt;= N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension ( N )
!&gt;         The original eigenvalues.  It is assumed that they are in
!&gt;         order, 0 &lt;= D(I) &lt; D(J)  for I &lt; J.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( N )
!&gt;         The components of the updating vector.
!&gt; </pre>
<p><i>DELTA</i></p>

<pre>!&gt;          DELTA is REAL array, dimension ( N )
!&gt;         If N .ne. 1, DELTA contains (D(j) - sigma_I) in its  j-th
!&gt;         component.  If N = 1, then DELTA(1) = 1.  The vector DELTA
!&gt;         contains the information necessary to construct the
!&gt;         (singular) eigenvectors.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         The scalar in the symmetric updating formula.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is REAL
!&gt;         The computed sigma_I, the I-th updated eigenvalue.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension ( N )
!&gt;         If N .ne. 1, WORK contains (D(j) + sigma_I) in its  j-th
!&gt;         component.  If N = 1, then WORK( 1 ) = 1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit
!&gt;         &gt; 0:  if INFO = 1, the updating process failed.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  Logical variable ORGATI (origin-at-i?) is used for distinguishing
!&gt;  whether D(i) or D(i+1) is treated as the origin.
!&gt;
!&gt;            ORGATI = .true.    origin at i
!&gt;            ORGATI = .false.   origin at i+1
!&gt;
!&gt;  Logical variable SWTCH3 (switch-for-3-poles?) is for noting
!&gt;  if we are working with THREE poles!
!&gt;
!&gt;  MAXIT is the maximum number of iterations allowed for each
!&gt;  eigenvalue.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
