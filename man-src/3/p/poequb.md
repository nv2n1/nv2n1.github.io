---
title: "poequb(3)"
name: "poequb"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poequb/"
description: "poequb – poequb: equilibration, power of 2"
---

<p>poequb – poequb: equilibration, power of 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpoequb (n, a, lda, s, scond, amax, info) CPOEQUB subroutine dpoequb (n, a, lda, s, scond, amax, info) DPOEQUB subroutine spoequb (n, a, lda, s, scond, amax, info) SPOEQUB subroutine zpoequb (n, a, lda, s, scond, amax, info) ZPOEQUB</p> <h2>Function Documentation</h2> <h3>subroutine cpoequb (integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, integer info)</h3>
<p><b>CPOEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOEQUB computes row and column scalings intended to equilibrate a
!&gt; Hermitian positive definite matrix A and reduce its condition number
!&gt; (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt;
!&gt; This routine differs from CPOEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled diagonal entries are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The N-by-N Hermitian positive definite matrix whose scaling
!&gt;          factors are to be computed.  Only the diagonal elements of A
!&gt;          are referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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

<p>NAG Ltd.</p> <h3>subroutine dpoequb (integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, integer info)</h3>
<p><b>DPOEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOEQUB computes row and column scalings intended to equilibrate a
!&gt; symmetric positive definite matrix A and reduce its condition number
!&gt; (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt;
!&gt; This routine differs from DPOEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled diagonal entries are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The N-by-N symmetric positive definite matrix whose scaling
!&gt;          factors are to be computed.  Only the diagonal elements of A
!&gt;          are referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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

<p>NAG Ltd.</p> <h3>subroutine spoequb (integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, integer info)</h3>
<p><b>SPOEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOEQUB computes row and column scalings intended to equilibrate a
!&gt; symmetric positive definite matrix A and reduce its condition number
!&gt; (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt;
!&gt; This routine differs from SPOEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled diagonal entries are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The N-by-N symmetric positive definite matrix whose scaling
!&gt;          factors are to be computed.  Only the diagonal elements of A
!&gt;          are referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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

<p>NAG Ltd.</p> <h3>subroutine zpoequb (integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, integer info)</h3>
<p><b>ZPOEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOEQUB computes row and column scalings intended to equilibrate a
!&gt; Hermitian positive definite matrix A and reduce its condition number
!&gt; (with respect to the two-norm).  S contains the scale factors,
!&gt; S(i) = 1/sqrt(A(i,i)), chosen so that the scaled matrix B with
!&gt; elements B(i,j) = S(i)*A(i,j)*S(j) has ones on the diagonal.  This
!&gt; choice of S puts the condition number of B within a factor N of the
!&gt; smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt;
!&gt; This routine differs from ZPOEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled diagonal entries are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The N-by-N Hermitian positive definite matrix whose scaling
!&gt;          factors are to be computed.  Only the diagonal elements of A
!&gt;          are referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
