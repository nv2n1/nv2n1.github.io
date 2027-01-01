---
title: "ungbr(3)"
name: "ungbr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ungbr/"
description: "ungbr – {un,or}gbr: generate Q, P from gebrd"
---

<p>ungbr – {un,or}gbr: generate Q, P from gebrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cungbr (vect, m, n, k, a, lda, tau, work, lwork, info) CUNGBR subroutine dorgbr (vect, m, n, k, a, lda, tau, work, lwork, info) DORGBR subroutine sorgbr (vect, m, n, k, a, lda, tau, work, lwork, info) SORGBR subroutine zungbr (vect, m, n, k, a, lda, tau, work, lwork, info) ZUNGBR</p> <h2>Function Documentation</h2> <h3>subroutine cungbr (character vect, integer m, integer n, integer k, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNGBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNGBR generates one of the complex unitary matrices Q or P**H
!&gt; determined by CGEBRD when reducing a complex matrix A to bidiagonal
!&gt; form: A = Q * B * P**H.  Q and P**H are defined as products of
!&gt; elementary reflectors H(i) or G(i) respectively.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an M-by-K matrix, and Q
!&gt; is of order M:
!&gt; if m &gt;= k, Q = H(1) H(2) . . . H(k) and CUNGBR returns the first n
!&gt; columns of Q, where m &gt;= n &gt;= k;
!&gt; if m &lt; k, Q = H(1) H(2) . . . H(m-1) and CUNGBR returns Q as an
!&gt; M-by-M matrix.
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-N matrix, and P**H
!&gt; is of order N:
!&gt; if k &lt; n, P**H = G(k) . . . G(2) G(1) and CUNGBR returns the first m
!&gt; rows of P**H, where n &gt;= m &gt;= k;
!&gt; if k &gt;= n, P**H = G(n-1) . . . G(2) G(1) and CUNGBR returns P**H as
!&gt; an N-by-N matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether the matrix Q or the matrix P**H is
!&gt;          required, as defined in the transformation applied by CGEBRD:
!&gt;          = 'Q':  generate Q;
!&gt;          = 'P':  generate P**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q or P**H to be returned.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q or P**H to be returned.
!&gt;          N &gt;= 0.
!&gt;          If VECT = 'Q', M &gt;= N &gt;= min(M,K);
!&gt;          if VECT = 'P', N &gt;= M &gt;= min(N,K).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          If VECT = 'Q', the number of columns in the original M-by-K
!&gt;          matrix reduced by CGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original K-by-N
!&gt;          matrix reduced by CGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by CGEBRD.
!&gt;          On exit, the M-by-N matrix Q or P**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= M.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension
!&gt;                                (min(M,K)) if VECT = 'Q'
!&gt;                                (min(N,K)) if VECT = 'P'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i), which determines Q or P**H, as
!&gt;          returned by CGEBRD in its array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,min(M,N)).
!&gt;          For optimum performance LWORK &gt;= min(M,N)*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorgbr (character vect, integer m, integer n, integer k, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORGBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORGBR generates one of the real orthogonal matrices Q or P**T
!&gt; determined by DGEBRD when reducing a real matrix A to bidiagonal
!&gt; form: A = Q * B * P**T.  Q and P**T are defined as products of
!&gt; elementary reflectors H(i) or G(i) respectively.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an M-by-K matrix, and Q
!&gt; is of order M:
!&gt; if m &gt;= k, Q = H(1) H(2) . . . H(k) and DORGBR returns the first n
!&gt; columns of Q, where m &gt;= n &gt;= k;
!&gt; if m &lt; k, Q = H(1) H(2) . . . H(m-1) and DORGBR returns Q as an
!&gt; M-by-M matrix.
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-N matrix, and P**T
!&gt; is of order N:
!&gt; if k &lt; n, P**T = G(k) . . . G(2) G(1) and DORGBR returns the first m
!&gt; rows of P**T, where n &gt;= m &gt;= k;
!&gt; if k &gt;= n, P**T = G(n-1) . . . G(2) G(1) and DORGBR returns P**T as
!&gt; an N-by-N matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether the matrix Q or the matrix P**T is
!&gt;          required, as defined in the transformation applied by DGEBRD:
!&gt;          = 'Q':  generate Q;
!&gt;          = 'P':  generate P**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q or P**T to be returned.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q or P**T to be returned.
!&gt;          N &gt;= 0.
!&gt;          If VECT = 'Q', M &gt;= N &gt;= min(M,K);
!&gt;          if VECT = 'P', N &gt;= M &gt;= min(N,K).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          If VECT = 'Q', the number of columns in the original M-by-K
!&gt;          matrix reduced by DGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original K-by-N
!&gt;          matrix reduced by DGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by DGEBRD.
!&gt;          On exit, the M-by-N matrix Q or P**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension
!&gt;                                (min(M,K)) if VECT = 'Q'
!&gt;                                (min(N,K)) if VECT = 'P'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i), which determines Q or P**T, as
!&gt;          returned by DGEBRD in its array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,min(M,N)).
!&gt;          For optimum performance LWORK &gt;= min(M,N)*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorgbr (character vect, integer m, integer n, integer k, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORGBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORGBR generates one of the real orthogonal matrices Q or P**T
!&gt; determined by SGEBRD when reducing a real matrix A to bidiagonal
!&gt; form: A = Q * B * P**T.  Q and P**T are defined as products of
!&gt; elementary reflectors H(i) or G(i) respectively.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an M-by-K matrix, and Q
!&gt; is of order M:
!&gt; if m &gt;= k, Q = H(1) H(2) . . . H(k) and SORGBR returns the first n
!&gt; columns of Q, where m &gt;= n &gt;= k;
!&gt; if m &lt; k, Q = H(1) H(2) . . . H(m-1) and SORGBR returns Q as an
!&gt; M-by-M matrix.
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-N matrix, and P**T
!&gt; is of order N:
!&gt; if k &lt; n, P**T = G(k) . . . G(2) G(1) and SORGBR returns the first m
!&gt; rows of P**T, where n &gt;= m &gt;= k;
!&gt; if k &gt;= n, P**T = G(n-1) . . . G(2) G(1) and SORGBR returns P**T as
!&gt; an N-by-N matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether the matrix Q or the matrix P**T is
!&gt;          required, as defined in the transformation applied by SGEBRD:
!&gt;          = 'Q':  generate Q;
!&gt;          = 'P':  generate P**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q or P**T to be returned.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q or P**T to be returned.
!&gt;          N &gt;= 0.
!&gt;          If VECT = 'Q', M &gt;= N &gt;= min(M,K);
!&gt;          if VECT = 'P', N &gt;= M &gt;= min(N,K).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          If VECT = 'Q', the number of columns in the original M-by-K
!&gt;          matrix reduced by SGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original K-by-N
!&gt;          matrix reduced by SGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by SGEBRD.
!&gt;          On exit, the M-by-N matrix Q or P**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension
!&gt;                                (min(M,K)) if VECT = 'Q'
!&gt;                                (min(N,K)) if VECT = 'P'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i), which determines Q or P**T, as
!&gt;          returned by SGEBRD in its array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,min(M,N)).
!&gt;          For optimum performance LWORK &gt;= min(M,N)*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zungbr (character vect, integer m, integer n, integer k, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNGBR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNGBR generates one of the complex unitary matrices Q or P**H
!&gt; determined by ZGEBRD when reducing a complex matrix A to bidiagonal
!&gt; form: A = Q * B * P**H.  Q and P**H are defined as products of
!&gt; elementary reflectors H(i) or G(i) respectively.
!&gt;
!&gt; If VECT = 'Q', A is assumed to have been an M-by-K matrix, and Q
!&gt; is of order M:
!&gt; if m &gt;= k, Q = H(1) H(2) . . . H(k) and ZUNGBR returns the first n
!&gt; columns of Q, where m &gt;= n &gt;= k;
!&gt; if m &lt; k, Q = H(1) H(2) . . . H(m-1) and ZUNGBR returns Q as an
!&gt; M-by-M matrix.
!&gt;
!&gt; If VECT = 'P', A is assumed to have been a K-by-N matrix, and P**H
!&gt; is of order N:
!&gt; if k &lt; n, P**H = G(k) . . . G(2) G(1) and ZUNGBR returns the first m
!&gt; rows of P**H, where n &gt;= m &gt;= k;
!&gt; if k &gt;= n, P**H = G(n-1) . . . G(2) G(1) and ZUNGBR returns P**H as
!&gt; an N-by-N matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          Specifies whether the matrix Q or the matrix P**H is
!&gt;          required, as defined in the transformation applied by ZGEBRD:
!&gt;          = 'Q':  generate Q;
!&gt;          = 'P':  generate P**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix Q or P**H to be returned.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Q or P**H to be returned.
!&gt;          N &gt;= 0.
!&gt;          If VECT = 'Q', M &gt;= N &gt;= min(M,K);
!&gt;          if VECT = 'P', N &gt;= M &gt;= min(N,K).
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          If VECT = 'Q', the number of columns in the original M-by-K
!&gt;          matrix reduced by ZGEBRD.
!&gt;          If VECT = 'P', the number of rows in the original K-by-N
!&gt;          matrix reduced by ZGEBRD.
!&gt;          K &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the vectors which define the elementary reflectors,
!&gt;          as returned by ZGEBRD.
!&gt;          On exit, the M-by-N matrix Q or P**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= M.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension
!&gt;                                (min(M,K)) if VECT = 'Q'
!&gt;                                (min(N,K)) if VECT = 'P'
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i) or G(i), which determines Q or P**H, as
!&gt;          returned by ZGEBRD in its array argument TAUQ or TAUP.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,min(M,N)).
!&gt;          For optimum performance LWORK &gt;= min(M,N)*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
