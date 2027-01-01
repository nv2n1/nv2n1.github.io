---
title: "lagtf(3)"
name: "lagtf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lagtf/"
description: "lagtf – lagtf: LU factor of (T - λI)"
---

<p>lagtf – lagtf: LU factor of (T - λI)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlagtf (n, a, lambda, b, c, tol, d, in, info) DLAGTF computes an LU factorization of a matrix T-λI, where T is a general tridiagonal matrix, and λ a scalar, using partial pivoting with row interchanges. subroutine slagtf (n, a, lambda, b, c, tol, d, in, info) SLAGTF computes an LU factorization of a matrix T-λI, where T is a general tridiagonal matrix, and λ a scalar, using partial pivoting with row interchanges.</p> <h2>Function Documentation</h2> <h3>subroutine dlagtf (integer n, double precision, dimension( * ) a, double precision lambda, double precision, dimension( * ) b, double precision, dimension( * ) c, double precision tol, double precision, dimension( * ) d, integer, dimension( * ) in, integer info)</h3>
<p><b>DLAGTF</b> computes an LU factorization of a matrix T-λI, where T is a general tridiagonal matrix, and λ a scalar, using partial pivoting with row interchanges.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAGTF factorizes the matrix (T - lambda*I), where T is an n by n
!&gt; tridiagonal matrix and lambda is a scalar, as
!&gt;
!&gt;    T - lambda*I = PLU,
!&gt;
!&gt; where P is a permutation matrix, L is a unit lower tridiagonal matrix
!&gt; with at most one non-zero sub-diagonal elements per column and U is
!&gt; an upper triangular matrix with at most two non-zero super-diagonal
!&gt; elements per column.
!&gt;
!&gt; The factorization is obtained by Gaussian elimination with partial
!&gt; pivoting and implicit row scaling.
!&gt;
!&gt; The parameter LAMBDA is included in the routine so that DLAGTF may
!&gt; be used, in conjunction with DLAGTS, to obtain eigenvectors of T by
!&gt; inverse iteration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, A must contain the diagonal elements of T.
!&gt;
!&gt;          On exit, A is overwritten by the n diagonal elements of the
!&gt;          upper triangular matrix U of the factorization of T.
!&gt; </pre>
<p><i>LAMBDA</i></p>

<pre>!&gt;          LAMBDA is DOUBLE PRECISION
!&gt;          On entry, the scalar lambda.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, B must contain the (n-1) super-diagonal elements of
!&gt;          T.
!&gt;
!&gt;          On exit, B is overwritten by the (n-1) super-diagonal
!&gt;          elements of the matrix U of the factorization of T.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, C must contain the (n-1) sub-diagonal elements of
!&gt;          T.
!&gt;
!&gt;          On exit, C is overwritten by the (n-1) sub-diagonal elements
!&gt;          of the matrix L of the factorization of T.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is DOUBLE PRECISION
!&gt;          On entry, a relative tolerance used to indicate whether or
!&gt;          not the matrix (T - lambda*I) is nearly singular. TOL should
!&gt;          normally be chose as approximately the largest relative error
!&gt;          in the elements of T. For example, if the elements of T are
!&gt;          correct to about 4 significant figures, then TOL should be
!&gt;          set to about 5*10**(-4). If TOL is supplied as less than eps,
!&gt;          where eps is the relative machine precision, then the value
!&gt;          eps is used in place of TOL.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N-2)
!&gt;          On exit, D is overwritten by the (n-2) second super-diagonal
!&gt;          elements of the matrix U of the factorization of T.
!&gt; </pre>
<p><i>IN</i></p>

<pre>!&gt;          IN is INTEGER array, dimension (N)
!&gt;          On exit, IN contains details of the permutation matrix P. If
!&gt;          an interchange occurred at the kth step of the elimination,
!&gt;          then IN(k) = 1, otherwise IN(k) = 0. The element IN(n)
!&gt;          returns the smallest positive integer j such that
!&gt;
!&gt;             abs( u(j,j) ) &lt;= norm( (T - lambda*I)(j) )*TOL,
!&gt;
!&gt;          where norm( A(j) ) denotes the sum of the absolute values of
!&gt;          the jth row of the matrix A. If no such j exists then IN(n)
!&gt;          is returned as zero. If IN(n) is returned as positive, then a
!&gt;          diagonal element of U is small, indicating that
!&gt;          (T - lambda*I) is singular or nearly singular,
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the kth argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slagtf (integer n, real, dimension( * ) a, real lambda, real, dimension( * ) b, real, dimension( * ) c, real tol, real, dimension( * ) d, integer, dimension( * ) in, integer info)</h3>
<p><b>SLAGTF</b> computes an LU factorization of a matrix T-λI, where T is a general tridiagonal matrix, and λ a scalar, using partial pivoting with row interchanges.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAGTF factorizes the matrix (T - lambda*I), where T is an n by n
!&gt; tridiagonal matrix and lambda is a scalar, as
!&gt;
!&gt;    T - lambda*I = PLU,
!&gt;
!&gt; where P is a permutation matrix, L is a unit lower tridiagonal matrix
!&gt; with at most one non-zero sub-diagonal elements per column and U is
!&gt; an upper triangular matrix with at most two non-zero super-diagonal
!&gt; elements per column.
!&gt;
!&gt; The factorization is obtained by Gaussian elimination with partial
!&gt; pivoting and implicit row scaling.
!&gt;
!&gt; The parameter LAMBDA is included in the routine so that SLAGTF may
!&gt; be used, in conjunction with SLAGTS, to obtain eigenvectors of T by
!&gt; inverse iteration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (N)
!&gt;          On entry, A must contain the diagonal elements of T.
!&gt;
!&gt;          On exit, A is overwritten by the n diagonal elements of the
!&gt;          upper triangular matrix U of the factorization of T.
!&gt; </pre>
<p><i>LAMBDA</i></p>

<pre>!&gt;          LAMBDA is REAL
!&gt;          On entry, the scalar lambda.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (N-1)
!&gt;          On entry, B must contain the (n-1) super-diagonal elements of
!&gt;          T.
!&gt;
!&gt;          On exit, B is overwritten by the (n-1) super-diagonal
!&gt;          elements of the matrix U of the factorization of T.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N-1)
!&gt;          On entry, C must contain the (n-1) sub-diagonal elements of
!&gt;          T.
!&gt;
!&gt;          On exit, C is overwritten by the (n-1) sub-diagonal elements
!&gt;          of the matrix L of the factorization of T.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is REAL
!&gt;          On entry, a relative tolerance used to indicate whether or
!&gt;          not the matrix (T - lambda*I) is nearly singular. TOL should
!&gt;          normally be chose as approximately the largest relative error
!&gt;          in the elements of T. For example, if the elements of T are
!&gt;          correct to about 4 significant figures, then TOL should be
!&gt;          set to about 5*10**(-4). If TOL is supplied as less than eps,
!&gt;          where eps is the relative machine precision, then the value
!&gt;          eps is used in place of TOL.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N-2)
!&gt;          On exit, D is overwritten by the (n-2) second super-diagonal
!&gt;          elements of the matrix U of the factorization of T.
!&gt; </pre>
<p><i>IN</i></p>

<pre>!&gt;          IN is INTEGER array, dimension (N)
!&gt;          On exit, IN contains details of the permutation matrix P. If
!&gt;          an interchange occurred at the kth step of the elimination,
!&gt;          then IN(k) = 1, otherwise IN(k) = 0. The element IN(n)
!&gt;          returns the smallest positive integer j such that
!&gt;
!&gt;             abs( u(j,j) ) &lt;= norm( (T - lambda*I)(j) )*TOL,
!&gt;
!&gt;          where norm( A(j) ) denotes the sum of the absolute values of
!&gt;          the jth row of the matrix A. If no such j exists then IN(n)
!&gt;          is returned as zero. If IN(n) is returned as positive, then a
!&gt;          diagonal element of U is small, indicating that
!&gt;          (T - lambda*I) is singular or nearly singular,
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the kth argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
