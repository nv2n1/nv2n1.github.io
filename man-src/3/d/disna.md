---
title: "disna(3)"
name: "disna"
section: "3"
letter: "d"
url: "/docs/linux/man/3-disna/"
description: "disna – disna: eig condition numbers"
---

<p>disna – disna: eig condition numbers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ddisna (job, m, n, d, sep, info) DDISNA subroutine sdisna (job, m, n, d, sep, info) SDISNA</p> <h2>Function Documentation</h2> <h3>subroutine ddisna (character job, integer m, integer n, double precision, dimension( * ) d, double precision, dimension( * ) sep, integer info)</h3>
<p><b>DDISNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DDISNA computes the reciprocal condition numbers for the eigenvectors
!&gt; of a real symmetric or complex Hermitian matrix or for the left or
!&gt; right singular vectors of a general m-by-n matrix. The reciprocal
!&gt; condition number is the 'gap' between the corresponding eigenvalue or
!&gt; singular value and the nearest other one.
!&gt;
!&gt; The bound on the error, measured by angle in radians, in the I-th
!&gt; computed vector is given by
!&gt;
!&gt;        DLAMCH( 'E' ) * ( ANORM / SEP( I ) )
!&gt;
!&gt; where ANORM = 2-norm(A) = max( abs( D(j) ) ).  SEP(I) is not allowed
!&gt; to be smaller than DLAMCH( 'E' )*ANORM in order to limit the size of
!&gt; the error bound.
!&gt;
!&gt; DDISNA may also be used to compute error bounds for eigenvectors of
!&gt; the generalized symmetric definite eigenproblem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies for which problem the reciprocal condition numbers
!&gt;          should be computed:
!&gt;          = 'E':  the eigenvectors of a symmetric/Hermitian matrix;
!&gt;          = 'L':  the left singular vectors of a general matrix;
!&gt;          = 'R':  the right singular vectors of a general matrix.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          If JOB = 'L' or 'R', the number of columns of the matrix,
!&gt;          in which case N &gt;= 0. Ignored if JOB = 'E'.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (M) if JOB = 'E'
!&gt;                              dimension (min(M,N)) if JOB = 'L' or 'R'
!&gt;          The eigenvalues (if JOB = 'E') or singular values (if JOB =
!&gt;          'L' or 'R') of the matrix, in either increasing or decreasing
!&gt;          order. If singular values, they must be non-negative.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is DOUBLE PRECISION array, dimension (M) if JOB = 'E'
!&gt;                               dimension (min(M,N)) if JOB = 'L' or 'R'
!&gt;          The reciprocal condition numbers of the vectors.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sdisna (character job, integer m, integer n, real, dimension( * ) d, real, dimension( * ) sep, integer info)</h3>
<p><b>SDISNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SDISNA computes the reciprocal condition numbers for the eigenvectors
!&gt; of a real symmetric or complex Hermitian matrix or for the left or
!&gt; right singular vectors of a general m-by-n matrix. The reciprocal
!&gt; condition number is the 'gap' between the corresponding eigenvalue or
!&gt; singular value and the nearest other one.
!&gt;
!&gt; The bound on the error, measured by angle in radians, in the I-th
!&gt; computed vector is given by
!&gt;
!&gt;        SLAMCH( 'E' ) * ( ANORM / SEP( I ) )
!&gt;
!&gt; where ANORM = 2-norm(A) = max( abs( D(j) ) ).  SEP(I) is not allowed
!&gt; to be smaller than SLAMCH( 'E' )*ANORM in order to limit the size of
!&gt; the error bound.
!&gt;
!&gt; SDISNA may also be used to compute error bounds for eigenvectors of
!&gt; the generalized symmetric definite eigenproblem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies for which problem the reciprocal condition numbers
!&gt;          should be computed:
!&gt;          = 'E':  the eigenvectors of a symmetric/Hermitian matrix;
!&gt;          = 'L':  the left singular vectors of a general matrix;
!&gt;          = 'R':  the right singular vectors of a general matrix.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          If JOB = 'L' or 'R', the number of columns of the matrix,
!&gt;          in which case N &gt;= 0. Ignored if JOB = 'E'.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (M) if JOB = 'E'
!&gt;                              dimension (min(M,N)) if JOB = 'L' or 'R'
!&gt;          The eigenvalues (if JOB = 'E') or singular values (if JOB =
!&gt;          'L' or 'R') of the matrix, in either increasing or decreasing
!&gt;          order. If singular values, they must be non-negative.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is REAL array, dimension (M) if JOB = 'E'
!&gt;                               dimension (min(M,N)) if JOB = 'L' or 'R'
!&gt;          The reciprocal condition numbers of the vectors.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
