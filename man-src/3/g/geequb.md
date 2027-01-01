---
title: "geequb(3)"
name: "geequb"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geequb/"
description: "geequb – geequb: equilibration, power of 2"
---

<p>geequb – geequb: equilibration, power of 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeequb (m, n, a, lda, r, c, rowcnd, colcnd, amax, info) CGEEQUB subroutine dgeequb (m, n, a, lda, r, c, rowcnd, colcnd, amax, info) DGEEQUB subroutine sgeequb (m, n, a, lda, r, c, rowcnd, colcnd, amax, info) SGEEQUB subroutine zgeequb (m, n, a, lda, r, c, rowcnd, colcnd, amax, info) ZGEEQUB</p> <h2>Function Documentation</h2> <h3>subroutine cgeequb (integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) r, real, dimension( * ) c, real rowcnd, real colcnd, real amax, integer info)</h3>
<p><b>CGEEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEEQUB computes row and column scalings intended to equilibrate an
!&gt; M-by-N matrix A and reduce its condition number.  R returns the row
!&gt; scale factors and C the column scale factors, chosen to try to make
!&gt; the largest element in each row and column of the matrix B with
!&gt; elements B(i,j)=R(i)*A(i,j)*C(j) have an absolute value of at most
!&gt; the radix.
!&gt;
!&gt; R(i) and C(j) are restricted to be a power of the radix between
!&gt; SMLNUM = smallest safe number and BIGNUM = largest safe number.  Use
!&gt; of these scaling factors is not guaranteed to reduce the condition
!&gt; number of A but works well in practice.
!&gt;
!&gt; This routine differs from CGEEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled entries' magnitudes are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The M-by-N matrix whose equilibration factors are
!&gt;          to be computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (M)
!&gt;          If INFO = 0 or INFO &gt; M, R contains the row scale factors
!&gt;          for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;          If INFO = 0,  C contains the column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is REAL
!&gt;          If INFO = 0 or INFO &gt; M, ROWCND contains the ratio of the
!&gt;          smallest R(i) to the largest R(i).  If ROWCND &gt;= 0.1 and
!&gt;          AMAX is neither too large nor too small, it is not worth
!&gt;          scaling by R.
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is REAL
!&gt;          If INFO = 0, COLCND contains the ratio of the smallest
!&gt;          C(i) to the largest C(i).  If COLCND &gt;= 0.1, it is not
!&gt;          worth scaling by C.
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
!&gt;          &gt; 0:  if INFO = i,  and i is
!&gt;                &lt;= M:  the i-th row of A is exactly zero
!&gt;                &gt;  M:  the (i-M)-th column of A is exactly zero
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgeequb (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision rowcnd, double precision colcnd, double precision amax, integer info)</h3>
<p><b>DGEEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEEQUB computes row and column scalings intended to equilibrate an
!&gt; M-by-N matrix A and reduce its condition number.  R returns the row
!&gt; scale factors and C the column scale factors, chosen to try to make
!&gt; the largest element in each row and column of the matrix B with
!&gt; elements B(i,j)=R(i)*A(i,j)*C(j) have an absolute value of at most
!&gt; the radix.
!&gt;
!&gt; R(i) and C(j) are restricted to be a power of the radix between
!&gt; SMLNUM = smallest safe number and BIGNUM = largest safe number.  Use
!&gt; of these scaling factors is not guaranteed to reduce the condition
!&gt; number of A but works well in practice.
!&gt;
!&gt; This routine differs from DGEEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled entries' magnitudes are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The M-by-N matrix whose equilibration factors are
!&gt;          to be computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (M)
!&gt;          If INFO = 0 or INFO &gt; M, R contains the row scale factors
!&gt;          for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0,  C contains the column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is DOUBLE PRECISION
!&gt;          If INFO = 0 or INFO &gt; M, ROWCND contains the ratio of the
!&gt;          smallest R(i) to the largest R(i).  If ROWCND &gt;= 0.1 and
!&gt;          AMAX is neither too large nor too small, it is not worth
!&gt;          scaling by R.
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is DOUBLE PRECISION
!&gt;          If INFO = 0, COLCND contains the ratio of the smallest
!&gt;          C(i) to the largest C(i).  If COLCND &gt;= 0.1, it is not
!&gt;          worth scaling by C.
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
!&gt;          &gt; 0:  if INFO = i,  and i is
!&gt;                &lt;= M:  the i-th row of A is exactly zero
!&gt;                &gt;  M:  the (i-M)-th column of A is exactly zero
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgeequb (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) r, real, dimension( * ) c, real rowcnd, real colcnd, real amax, integer info)</h3>
<p><b>SGEEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEEQUB computes row and column scalings intended to equilibrate an
!&gt; M-by-N matrix A and reduce its condition number.  R returns the row
!&gt; scale factors and C the column scale factors, chosen to try to make
!&gt; the largest element in each row and column of the matrix B with
!&gt; elements B(i,j)=R(i)*A(i,j)*C(j) have an absolute value of at most
!&gt; the radix.
!&gt;
!&gt; R(i) and C(j) are restricted to be a power of the radix between
!&gt; SMLNUM = smallest safe number and BIGNUM = largest safe number.  Use
!&gt; of these scaling factors is not guaranteed to reduce the condition
!&gt; number of A but works well in practice.
!&gt;
!&gt; This routine differs from SGEEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled entries' magnitudes are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The M-by-N matrix whose equilibration factors are
!&gt;          to be computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (M)
!&gt;          If INFO = 0 or INFO &gt; M, R contains the row scale factors
!&gt;          for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;          If INFO = 0,  C contains the column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is REAL
!&gt;          If INFO = 0 or INFO &gt; M, ROWCND contains the ratio of the
!&gt;          smallest R(i) to the largest R(i).  If ROWCND &gt;= 0.1 and
!&gt;          AMAX is neither too large nor too small, it is not worth
!&gt;          scaling by R.
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is REAL
!&gt;          If INFO = 0, COLCND contains the ratio of the smallest
!&gt;          C(i) to the largest C(i).  If COLCND &gt;= 0.1, it is not
!&gt;          worth scaling by C.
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
!&gt;          &gt; 0:  if INFO = i,  and i is
!&gt;                &lt;= M:  the i-th row of A is exactly zero
!&gt;                &gt;  M:  the (i-M)-th column of A is exactly zero
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgeequb (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision rowcnd, double precision colcnd, double precision amax, integer info)</h3>
<p><b>ZGEEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEEQUB computes row and column scalings intended to equilibrate an
!&gt; M-by-N matrix A and reduce its condition number.  R returns the row
!&gt; scale factors and C the column scale factors, chosen to try to make
!&gt; the largest element in each row and column of the matrix B with
!&gt; elements B(i,j)=R(i)*A(i,j)*C(j) have an absolute value of at most
!&gt; the radix.
!&gt;
!&gt; R(i) and C(j) are restricted to be a power of the radix between
!&gt; SMLNUM = smallest safe number and BIGNUM = largest safe number.  Use
!&gt; of these scaling factors is not guaranteed to reduce the condition
!&gt; number of A but works well in practice.
!&gt;
!&gt; This routine differs from ZGEEQU by restricting the scaling factors
!&gt; to a power of the radix.  Barring over- and underflow, scaling by
!&gt; these factors introduces no additional rounding errors.  However, the
!&gt; scaled entries' magnitudes are no longer approximately 1 but lie
!&gt; between sqrt(radix) and 1/sqrt(radix).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The M-by-N matrix whose equilibration factors are
!&gt;          to be computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (M)
!&gt;          If INFO = 0 or INFO &gt; M, R contains the row scale factors
!&gt;          for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0,  C contains the column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is DOUBLE PRECISION
!&gt;          If INFO = 0 or INFO &gt; M, ROWCND contains the ratio of the
!&gt;          smallest R(i) to the largest R(i).  If ROWCND &gt;= 0.1 and
!&gt;          AMAX is neither too large nor too small, it is not worth
!&gt;          scaling by R.
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is DOUBLE PRECISION
!&gt;          If INFO = 0, COLCND contains the ratio of the smallest
!&gt;          C(i) to the largest C(i).  If COLCND &gt;= 0.1, it is not
!&gt;          worth scaling by C.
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
!&gt;          &gt; 0:  if INFO = i,  and i is
!&gt;                &lt;= M:  the i-th row of A is exactly zero
!&gt;                &gt;  M:  the (i-M)-th column of A is exactly zero
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
