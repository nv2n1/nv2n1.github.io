---
title: "gbbrd(3)"
name: "gbbrd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbbrd/"
description: "gbbrd – gbbrd: band to bidiagonal"
---

<p>gbbrd – gbbrd: band to bidiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgbbrd (vect, m, n, ncc, kl, ku, ab, ldab, d, e, q, ldq, pt, ldpt, c, ldc, work, rwork, info) CGBBRD subroutine dgbbrd (vect, m, n, ncc, kl, ku, ab, ldab, d, e, q, ldq, pt, ldpt, c, ldc, work, info) DGBBRD subroutine sgbbrd (vect, m, n, ncc, kl, ku, ab, ldab, d, e, q, ldq, pt, ldpt, c, ldc, work, info) SGBBRD subroutine zgbbrd (vect, m, n, ncc, kl, ku, ab, ldab, d, e, q, ldq, pt, ldpt, c, ldc, work, rwork, info) ZGBBRD</p> <h2>Function Documentation</h2> <h3>subroutine cgbbrd (character vect, integer m, integer n, integer ncc, integer kl, integer ku, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldpt, * ) pt, integer ldpt, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CGBBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGBBRD reduces a complex general m-by-n band matrix A to real upper
!&gt; bidiagonal form B by a unitary transformation: Q**H * A * P = B.
!&gt;
!&gt; The routine computes B, and optionally forms Q or P**H, or computes
!&gt; Q**H*C for a given matrix C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether or not the matrices Q and P**H are to be
!&gt;          formed.
!&gt;          = 'N': do not form Q or P**H;
!&gt;          = 'Q': form Q only;
!&gt;          = 'P': form P**H only;
!&gt;          = 'B': form both.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C.  NCC &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals of the matrix A. KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals of the matrix A. KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the m-by-n band matrix A, stored in rows 1 to
!&gt;          KL+KU+1. The j-th column of A is stored in the j-th column of
!&gt;          the array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl).
!&gt;          On exit, A is overwritten by values generated during the
!&gt;          reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A. LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (min(M,N)-1)
!&gt;          The superdiagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,M)
!&gt;          If VECT = 'Q' or 'B', the m-by-m unitary matrix Q.
!&gt;          If VECT = 'N' or 'P', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if VECT = 'Q' or 'B'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>PT</i></p>

<pre>!&gt;          PT is COMPLEX array, dimension (LDPT,N)
!&gt;          If VECT = 'P' or 'B', the n-by-n unitary matrix P'.
!&gt;          If VECT = 'N' or 'Q', the array PT is not referenced.
!&gt; </pre>
<p><i>LDPT</i></p>

<pre>!&gt;          LDPT is INTEGER
!&gt;          The leading dimension of the array PT.
!&gt;          LDPT &gt;= max(1,N) if VECT = 'P' or 'B'; LDPT &gt;= 1 otherwise.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,NCC)
!&gt;          On entry, an m-by-ncc matrix C.
!&gt;          On exit, C is overwritten by Q**H*C.
!&gt;          C is not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,M) if NCC &gt; 0; LDC &gt;= 1 if NCC = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (max(M,N))
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgbbrd (character vect, integer m, integer n, integer ncc, integer kl, integer ku, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldpt, * ) pt, integer ldpt, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGBBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGBBRD reduces a real general m-by-n band matrix A to upper
!&gt; bidiagonal form B by an orthogonal transformation: Q**T * A * P = B.
!&gt;
!&gt; The routine computes B, and optionally forms Q or P**T, or computes
!&gt; Q**T*C for a given matrix C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether or not the matrices Q and P**T are to be
!&gt;          formed.
!&gt;          = 'N': do not form Q or P**T;
!&gt;          = 'Q': form Q only;
!&gt;          = 'P': form P**T only;
!&gt;          = 'B': form both.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C.  NCC &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals of the matrix A. KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals of the matrix A. KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the m-by-n band matrix A, stored in rows 1 to
!&gt;          KL+KU+1. The j-th column of A is stored in the j-th column of
!&gt;          the array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl).
!&gt;          On exit, A is overwritten by values generated during the
!&gt;          reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A. LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (min(M,N)-1)
!&gt;          The superdiagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,M)
!&gt;          If VECT = 'Q' or 'B', the m-by-m orthogonal matrix Q.
!&gt;          If VECT = 'N' or 'P', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if VECT = 'Q' or 'B'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>PT</i></p>

<pre>!&gt;          PT is DOUBLE PRECISION array, dimension (LDPT,N)
!&gt;          If VECT = 'P' or 'B', the n-by-n orthogonal matrix P'.
!&gt;          If VECT = 'N' or 'Q', the array PT is not referenced.
!&gt; </pre>
<p><i>LDPT</i></p>

<pre>!&gt;          LDPT is INTEGER
!&gt;          The leading dimension of the array PT.
!&gt;          LDPT &gt;= max(1,N) if VECT = 'P' or 'B'; LDPT &gt;= 1 otherwise.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,NCC)
!&gt;          On entry, an m-by-ncc matrix C.
!&gt;          On exit, C is overwritten by Q**T*C.
!&gt;          C is not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,M) if NCC &gt; 0; LDC &gt;= 1 if NCC = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*max(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgbbrd (character vect, integer m, integer n, integer ncc, integer kl, integer ku, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldpt, * ) pt, integer ldpt, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer info)</h3>
<p><b>SGBBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGBBRD reduces a real general m-by-n band matrix A to upper
!&gt; bidiagonal form B by an orthogonal transformation: Q**T * A * P = B.
!&gt;
!&gt; The routine computes B, and optionally forms Q or P**T, or computes
!&gt; Q**T*C for a given matrix C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether or not the matrices Q and P**T are to be
!&gt;          formed.
!&gt;          = 'N': do not form Q or P**T;
!&gt;          = 'Q': form Q only;
!&gt;          = 'P': form P**T only;
!&gt;          = 'B': form both.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C.  NCC &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals of the matrix A. KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals of the matrix A. KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the m-by-n band matrix A, stored in rows 1 to
!&gt;          KL+KU+1. The j-th column of A is stored in the j-th column of
!&gt;          the array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl).
!&gt;          On exit, A is overwritten by values generated during the
!&gt;          reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A. LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (min(M,N)-1)
!&gt;          The superdiagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,M)
!&gt;          If VECT = 'Q' or 'B', the m-by-m orthogonal matrix Q.
!&gt;          If VECT = 'N' or 'P', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if VECT = 'Q' or 'B'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>PT</i></p>

<pre>!&gt;          PT is REAL array, dimension (LDPT,N)
!&gt;          If VECT = 'P' or 'B', the n-by-n orthogonal matrix P'.
!&gt;          If VECT = 'N' or 'Q', the array PT is not referenced.
!&gt; </pre>
<p><i>LDPT</i></p>

<pre>!&gt;          LDPT is INTEGER
!&gt;          The leading dimension of the array PT.
!&gt;          LDPT &gt;= max(1,N) if VECT = 'P' or 'B'; LDPT &gt;= 1 otherwise.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,NCC)
!&gt;          On entry, an m-by-ncc matrix C.
!&gt;          On exit, C is overwritten by Q**T*C.
!&gt;          C is not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,M) if NCC &gt; 0; LDC &gt;= 1 if NCC = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*max(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgbbrd (character vect, integer m, integer n, integer ncc, integer kl, integer ku, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldpt, * ) pt, integer ldpt, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZGBBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGBBRD reduces a complex general m-by-n band matrix A to real upper
!&gt; bidiagonal form B by a unitary transformation: Q**H * A * P = B.
!&gt;
!&gt; The routine computes B, and optionally forms Q or P**H, or computes
!&gt; Q**H*C for a given matrix C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether or not the matrices Q and P**H are to be
!&gt;          formed.
!&gt;          = 'N': do not form Q or P**H;
!&gt;          = 'Q': form Q only;
!&gt;          = 'P': form P**H only;
!&gt;          = 'B': form both.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C.  NCC &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals of the matrix A. KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals of the matrix A. KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the m-by-n band matrix A, stored in rows 1 to
!&gt;          KL+KU+1. The j-th column of A is stored in the j-th column of
!&gt;          the array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl).
!&gt;          On exit, A is overwritten by values generated during the
!&gt;          reduction.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array A. LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (min(M,N)-1)
!&gt;          The superdiagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,M)
!&gt;          If VECT = 'Q' or 'B', the m-by-m unitary matrix Q.
!&gt;          If VECT = 'N' or 'P', the array Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if VECT = 'Q' or 'B'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>PT</i></p>

<pre>!&gt;          PT is COMPLEX*16 array, dimension (LDPT,N)
!&gt;          If VECT = 'P' or 'B', the n-by-n unitary matrix P'.
!&gt;          If VECT = 'N' or 'Q', the array PT is not referenced.
!&gt; </pre>
<p><i>LDPT</i></p>

<pre>!&gt;          LDPT is INTEGER
!&gt;          The leading dimension of the array PT.
!&gt;          LDPT &gt;= max(1,N) if VECT = 'P' or 'B'; LDPT &gt;= 1 otherwise.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,NCC)
!&gt;          On entry, an m-by-ncc matrix C.
!&gt;          On exit, C is overwritten by Q**H*C.
!&gt;          C is not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,M) if NCC &gt; 0; LDC &gt;= 1 if NCC = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (max(M,N))
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(M,N))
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
