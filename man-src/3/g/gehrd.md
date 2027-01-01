---
title: "gehrd(3)"
name: "gehrd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gehrd/"
description: "gehrd – gehrd: reduction to Hessenberg"
---

<p>gehrd – gehrd: reduction to Hessenberg</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgehrd (n, ilo, ihi, a, lda, tau, work, lwork, info) CGEHRD subroutine dgehrd (n, ilo, ihi, a, lda, tau, work, lwork, info) DGEHRD subroutine sgehrd (n, ilo, ihi, a, lda, tau, work, lwork, info) SGEHRD subroutine zgehrd (n, ilo, ihi, a, lda, tau, work, lwork, info) ZGEHRD</p> <h2>Function Documentation</h2> <h3>subroutine cgehrd (integer n, integer ilo, integer ihi, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGEHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEHRD reduces a complex general matrix A to upper Hessenberg form H by
!&gt; an unitary similarity transformation:  Q**H * A * Q = H .
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          It is assumed that A is already upper triangular in rows
!&gt;          and columns 1:ILO-1 and IHI+1:N. ILO and IHI are normally
!&gt;          set by a previous call to CGEBAL; otherwise they should be
!&gt;          set to 1 and N respectively. See Further Details.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          elements below the first subdiagonal, with the array TAU,
!&gt;          represent the unitary matrix Q as a product of elementary
!&gt;          reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details). Elements 1:ILO-1 and IHI:N-1 of TAU are set to
!&gt;          zero.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of (ihi-ilo) elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(ilo) H(ilo+1) . . . H(ihi-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i) = 0, v(i+1) = 1 and v(ihi+1:n) = 0; v(i+2:ihi) is stored on
!&gt;  exit in A(i+2:ihi,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A are illustrated by the following example, with
!&gt;  n = 7, ilo = 2 and ihi = 6:
!&gt;
!&gt;  on entry,                        on exit,
!&gt;
!&gt;  ( a   a   a   a   a   a   a )    (  a   a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      h   h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  v4  h   h   h )
!&gt;  (                         a )    (                          a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This file is a slight modification of LAPACK-3.0's CGEHRD
!&gt;  subroutine incorporating improvements proposed by Quintana-Orti and
!&gt;  Van de Geijn (2006). (See CLAHR2.)
!&gt; </pre> <h3>subroutine dgehrd (integer n, integer ilo, integer ihi, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGEHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEHRD reduces a real general matrix A to upper Hessenberg form H by
!&gt; an orthogonal similarity transformation:  Q**T * A * Q = H .
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          It is assumed that A is already upper triangular in rows
!&gt;          and columns 1:ILO-1 and IHI+1:N. ILO and IHI are normally
!&gt;          set by a previous call to DGEBAL; otherwise they should be
!&gt;          set to 1 and N respectively. See Further Details.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          elements below the first subdiagonal, with the array TAU,
!&gt;          represent the orthogonal matrix Q as a product of elementary
!&gt;          reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details). Elements 1:ILO-1 and IHI:N-1 of TAU are set to
!&gt;          zero.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of (ihi-ilo) elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(ilo) H(ilo+1) . . . H(ihi-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i) = 0, v(i+1) = 1 and v(ihi+1:n) = 0; v(i+2:ihi) is stored on
!&gt;  exit in A(i+2:ihi,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A are illustrated by the following example, with
!&gt;  n = 7, ilo = 2 and ihi = 6:
!&gt;
!&gt;  on entry,                        on exit,
!&gt;
!&gt;  ( a   a   a   a   a   a   a )    (  a   a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      h   h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  v4  h   h   h )
!&gt;  (                         a )    (                          a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This file is a slight modification of LAPACK-3.0's DGEHRD
!&gt;  subroutine incorporating improvements proposed by Quintana-Orti and
!&gt;  Van de Geijn (2006). (See DLAHR2.)
!&gt; </pre> <h3>subroutine sgehrd (integer n, integer ilo, integer ihi, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGEHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEHRD reduces a real general matrix A to upper Hessenberg form H by
!&gt; an orthogonal similarity transformation:  Q**T * A * Q = H .
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          It is assumed that A is already upper triangular in rows
!&gt;          and columns 1:ILO-1 and IHI+1:N. ILO and IHI are normally
!&gt;          set by a previous call to SGEBAL; otherwise they should be
!&gt;          set to 1 and N respectively. See Further Details.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          elements below the first subdiagonal, with the array TAU,
!&gt;          represent the orthogonal matrix Q as a product of elementary
!&gt;          reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details). Elements 1:ILO-1 and IHI:N-1 of TAU are set to
!&gt;          zero.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of (ihi-ilo) elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(ilo) H(ilo+1) . . . H(ihi-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i) = 0, v(i+1) = 1 and v(ihi+1:n) = 0; v(i+2:ihi) is stored on
!&gt;  exit in A(i+2:ihi,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A are illustrated by the following example, with
!&gt;  n = 7, ilo = 2 and ihi = 6:
!&gt;
!&gt;  on entry,                        on exit,
!&gt;
!&gt;  ( a   a   a   a   a   a   a )    (  a   a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      h   h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  v4  h   h   h )
!&gt;  (                         a )    (                          a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This file is a slight modification of LAPACK-3.0's SGEHRD
!&gt;  subroutine incorporating improvements proposed by Quintana-Orti and
!&gt;  Van de Geijn (2006). (See SLAHR2.)
!&gt; </pre> <h3>subroutine zgehrd (integer n, integer ilo, integer ihi, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGEHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEHRD reduces a complex general matrix A to upper Hessenberg form H by
!&gt; an unitary similarity transformation:  Q**H * A * Q = H .
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          It is assumed that A is already upper triangular in rows
!&gt;          and columns 1:ILO-1 and IHI+1:N. ILO and IHI are normally
!&gt;          set by a previous call to ZGEBAL; otherwise they should be
!&gt;          set to 1 and N respectively. See Further Details.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          elements below the first subdiagonal, with the array TAU,
!&gt;          represent the unitary matrix Q as a product of elementary
!&gt;          reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-1)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details). Elements 1:ILO-1 and IHI:N-1 of TAU are set to
!&gt;          zero.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of (ihi-ilo) elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(ilo) H(ilo+1) . . . H(ihi-1).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i) = 0, v(i+1) = 1 and v(ihi+1:n) = 0; v(i+2:ihi) is stored on
!&gt;  exit in A(i+2:ihi,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A are illustrated by the following example, with
!&gt;  n = 7, ilo = 2 and ihi = 6:
!&gt;
!&gt;  on entry,                        on exit,
!&gt;
!&gt;  ( a   a   a   a   a   a   a )    (  a   a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      a   h   h   h   h   a )
!&gt;  (     a   a   a   a   a   a )    (      h   h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  h   h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  h   h   h   h )
!&gt;  (     a   a   a   a   a   a )    (      v2  v3  v4  h   h   h )
!&gt;  (                         a )    (                          a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This file is a slight modification of LAPACK-3.0's ZGEHRD
!&gt;  subroutine incorporating improvements proposed by Quintana-Orti and
!&gt;  Van de Geijn (2006). (See ZLAHR2.)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
