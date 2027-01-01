---
title: "ppequ(3)"
name: "ppequ"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppequ/"
description: "ppequ – ppequ: equilibration"
---

<p>ppequ – ppequ: equilibration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cppequ (uplo, n, ap, s, scond, amax, info) CPPEQU subroutine dppequ (uplo, n, ap, s, scond, amax, info) DPPEQU subroutine sppequ (uplo, n, ap, s, scond, amax, info) SPPEQU subroutine zppequ (uplo, n, ap, s, scond, amax, info) ZPPEQU</p> <h2>Function Documentation</h2> <h3>subroutine cppequ (character uplo, integer n, complex, dimension( * ) ap, real, dimension( * ) s, real scond, real amax, integer info)</h3>
<p><b>CPPEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPPEQU computes row and column scalings intended to equilibrate a
!&gt; Hermitian positive definite matrix A in packed storage and reduce
!&gt; its condition number (with respect to the two-norm).  S contains the
!&gt; scale factors, S(i)=1/sqrt(A(i,i)), chosen so that the scaled matrix
!&gt; B with elements B(i,j)=S(i)*A(i,j)*S(j) has ones on the diagonal.
!&gt; This choice of S puts the condition number of B within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the Hermitian matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dppequ (character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) s, double precision scond, double precision amax, integer info)</h3>
<p><b>DPPEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPPEQU computes row and column scalings intended to equilibrate a
!&gt; symmetric positive definite matrix A in packed storage and reduce
!&gt; its condition number (with respect to the two-norm).  S contains the
!&gt; scale factors, S(i)=1/sqrt(A(i,i)), chosen so that the scaled matrix
!&gt; B with elements B(i,j)=S(i)*A(i,j)*S(j) has ones on the diagonal.
!&gt; This choice of S puts the condition number of B within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sppequ (character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) s, real scond, real amax, integer info)</h3>
<p><b>SPPEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPPEQU computes row and column scalings intended to equilibrate a
!&gt; symmetric positive definite matrix A in packed storage and reduce
!&gt; its condition number (with respect to the two-norm).  S contains the
!&gt; scale factors, S(i)=1/sqrt(A(i,i)), chosen so that the scaled matrix
!&gt; B with elements B(i,j)=S(i)*A(i,j)*S(j) has ones on the diagonal.
!&gt; This choice of S puts the condition number of B within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zppequ (character uplo, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) s, double precision scond, double precision amax, integer info)</h3>
<p><b>ZPPEQU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPPEQU computes row and column scalings intended to equilibrate a
!&gt; Hermitian positive definite matrix A in packed storage and reduce
!&gt; its condition number (with respect to the two-norm).  S contains the
!&gt; scale factors, S(i)=1/sqrt(A(i,i)), chosen so that the scaled matrix
!&gt; B with elements B(i,j)=S(i)*A(i,j)*S(j) has ones on the diagonal.
!&gt; This choice of S puts the condition number of B within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The upper or lower triangle of the Hermitian matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i).  If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix element.  If AMAX is very
!&gt;          close to overflow or very close to underflow, the matrix
!&gt;          should be scaled.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
