---
title: "lagts(3)"
name: "lagts"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lagts/"
description: "lagts – lagts: LU solve of (T - λI) x = y"
---

<p>lagts – lagts: LU solve of (T - λI) x = y</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlagts (job, n, a, b, c, d, in, y, tol, info) DLAGTS solves the system of equations (T-λI)x = y or (T-λI)^Tx = y, where T is a general tridiagonal matrix and λ a scalar, using the LU factorization computed by slagtf. subroutine slagts (job, n, a, b, c, d, in, y, tol, info) SLAGTS solves the system of equations (T-λI)x = y or (T-λI)^Tx = y, where T is a general tridiagonal matrix and λ a scalar, using the LU factorization computed by slagtf.</p> <h2>Function Documentation</h2> <h3>subroutine dlagts (integer job, integer n, double precision, dimension( * ) a, double precision, dimension( * ) b, double precision, dimension( * ) c, double precision, dimension( * ) d, integer, dimension( * ) in, double precision, dimension( * ) y, double precision tol, integer info)</h3>
<p><b>DLAGTS</b> solves the system of equations (T-λI)x = y or (T-λI)^Tx = y, where T is a general tridiagonal matrix and λ a scalar, using the LU factorization computed by slagtf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAGTS may be used to solve one of the systems of equations
!&gt;
!&gt;    (T - lambda*I)*x = y   or   (T - lambda*I)**T*x = y,
!&gt;
!&gt; where T is an n by n tridiagonal matrix, for x, following the
!&gt; factorization of (T - lambda*I) as
!&gt;
!&gt;    (T - lambda*I) = P*L*U ,
!&gt;
!&gt; by routine DLAGTF. The choice of equation to be solved is
!&gt; controlled by the argument JOB, and in each case there is an option
!&gt; to perturb zero or very small diagonal elements of U, this option
!&gt; being intended for use in applications such as inverse iteration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is INTEGER
!&gt;          Specifies the job to be performed by DLAGTS as follows:
!&gt;          =  1: The equations  (T - lambda*I)x = y  are to be solved,
!&gt;                but diagonal elements of U are not to be perturbed.
!&gt;          = -1: The equations  (T - lambda*I)x = y  are to be solved
!&gt;                and, if overflow would otherwise occur, the diagonal
!&gt;                elements of U are to be perturbed. See argument TOL
!&gt;                below.
!&gt;          =  2: The equations  (T - lambda*I)**Tx = y  are to be solved,
!&gt;                but diagonal elements of U are not to be perturbed.
!&gt;          = -2: The equations  (T - lambda*I)**Tx = y  are to be solved
!&gt;                and, if overflow would otherwise occur, the diagonal
!&gt;                elements of U are to be perturbed. See argument TOL
!&gt;                below.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, A must contain the diagonal elements of U as
!&gt;          returned from DLAGTF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, B must contain the first super-diagonal elements of
!&gt;          U as returned from DLAGTF.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, C must contain the sub-diagonal elements of L as
!&gt;          returned from DLAGTF.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N-2)
!&gt;          On entry, D must contain the second super-diagonal elements
!&gt;          of U as returned from DLAGTF.
!&gt; </pre>
<p><i>IN</i></p>

<pre>!&gt;          IN is INTEGER array, dimension (N)
!&gt;          On entry, IN must contain details of the matrix P as returned
!&gt;          from DLAGTF.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the right hand side vector y.
!&gt;          On exit, Y is overwritten by the solution vector x.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is DOUBLE PRECISION
!&gt;          On entry, with  JOB &lt; 0, TOL should be the minimum
!&gt;          perturbation to be made to very small diagonal elements of U.
!&gt;          TOL should normally be chosen as about eps*norm(U), where eps
!&gt;          is the relative machine precision, but if TOL is supplied as
!&gt;          non-positive, then it is reset to eps*max( abs( u(i,j) ) ).
!&gt;          If  JOB &gt; 0  then TOL is not referenced.
!&gt;
!&gt;          On exit, TOL is changed as described above, only if TOL is
!&gt;          non-positive on entry. Otherwise TOL is unchanged.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  overflow would occur when computing the INFO(th)
!&gt;                element of the solution vector x. This can only occur
!&gt;                when JOB is supplied as positive and either means
!&gt;                that a diagonal element of U is very small, or that
!&gt;                the elements of the right-hand side vector y are very
!&gt;                large.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slagts (integer job, integer n, real, dimension( * ) a, real, dimension( * ) b, real, dimension( * ) c, real, dimension( * ) d, integer, dimension( * ) in, real, dimension( * ) y, real tol, integer info)</h3>
<p><b>SLAGTS</b> solves the system of equations (T-λI)x = y or (T-λI)^Tx = y, where T is a general tridiagonal matrix and λ a scalar, using the LU factorization computed by slagtf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAGTS may be used to solve one of the systems of equations
!&gt;
!&gt;    (T - lambda*I)*x = y   or   (T - lambda*I)**T*x = y,
!&gt;
!&gt; where T is an n by n tridiagonal matrix, for x, following the
!&gt; factorization of (T - lambda*I) as
!&gt;
!&gt;    (T - lambda*I) = P*L*U ,
!&gt;
!&gt; by routine SLAGTF. The choice of equation to be solved is
!&gt; controlled by the argument JOB, and in each case there is an option
!&gt; to perturb zero or very small diagonal elements of U, this option
!&gt; being intended for use in applications such as inverse iteration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is INTEGER
!&gt;          Specifies the job to be performed by SLAGTS as follows:
!&gt;          =  1: The equations  (T - lambda*I)x = y  are to be solved,
!&gt;                but diagonal elements of U are not to be perturbed.
!&gt;          = -1: The equations  (T - lambda*I)x = y  are to be solved
!&gt;                and, if overflow would otherwise occur, the diagonal
!&gt;                elements of U are to be perturbed. See argument TOL
!&gt;                below.
!&gt;          =  2: The equations  (T - lambda*I)**Tx = y  are to be solved,
!&gt;                but diagonal elements of U are not to be perturbed.
!&gt;          = -2: The equations  (T - lambda*I)**Tx = y  are to be solved
!&gt;                and, if overflow would otherwise occur, the diagonal
!&gt;                elements of U are to be perturbed. See argument TOL
!&gt;                below.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (N)
!&gt;          On entry, A must contain the diagonal elements of U as
!&gt;          returned from SLAGTF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (N-1)
!&gt;          On entry, B must contain the first super-diagonal elements of
!&gt;          U as returned from SLAGTF.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N-1)
!&gt;          On entry, C must contain the sub-diagonal elements of L as
!&gt;          returned from SLAGTF.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N-2)
!&gt;          On entry, D must contain the second super-diagonal elements
!&gt;          of U as returned from SLAGTF.
!&gt; </pre>
<p><i>IN</i></p>

<pre>!&gt;          IN is INTEGER array, dimension (N)
!&gt;          On entry, IN must contain details of the matrix P as returned
!&gt;          from SLAGTF.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension (N)
!&gt;          On entry, the right hand side vector y.
!&gt;          On exit, Y is overwritten by the solution vector x.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is REAL
!&gt;          On entry, with  JOB &lt; 0, TOL should be the minimum
!&gt;          perturbation to be made to very small diagonal elements of U.
!&gt;          TOL should normally be chosen as about eps*norm(U), where eps
!&gt;          is the relative machine precision, but if TOL is supplied as
!&gt;          non-positive, then it is reset to eps*max( abs( u(i,j) ) ).
!&gt;          If  JOB &gt; 0  then TOL is not referenced.
!&gt;
!&gt;          On exit, TOL is changed as described above, only if TOL is
!&gt;          non-positive on entry. Otherwise TOL is unchanged.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: overflow would occur when computing the INFO(th)
!&gt;               element of the solution vector x. This can only occur
!&gt;               when JOB is supplied as positive and either means
!&gt;               that a diagonal element of U is very small, or that
!&gt;               the elements of the right-hand side vector y are very
!&gt;               large.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
