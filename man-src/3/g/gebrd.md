---
title: "gebrd(3)"
name: "gebrd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gebrd/"
description: "gebrd – gebrd: reduction to bidiagonal"
---

<p>gebrd – gebrd: reduction to bidiagonal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgebrd (m, n, a, lda, d, e, tauq, taup, work, lwork, info) CGEBRD subroutine dgebrd (m, n, a, lda, d, e, tauq, taup, work, lwork, info) DGEBRD subroutine sgebrd (m, n, a, lda, d, e, tauq, taup, work, lwork, info) SGEBRD subroutine zgebrd (m, n, a, lda, d, e, tauq, taup, work, lwork, info) ZGEBRD</p> <h2>Function Documentation</h2> <h3>subroutine cgebrd (integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) tauq, complex, dimension( * ) taup, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGEBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEBRD reduces a general complex M-by-N matrix A to upper or lower
!&gt; bidiagonal form B by a unitary transformation: Q**H * A * P = B.
!&gt;
!&gt; If m &gt;= n, B is upper bidiagonal; if m &lt; n, B is lower bidiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N general matrix to be reduced.
!&gt;          On exit,
!&gt;          if m &gt;= n, the diagonal and the first superdiagonal are
!&gt;            overwritten with the upper bidiagonal matrix B; the
!&gt;            elements below the diagonal, with the array TAUQ, represent
!&gt;            the unitary matrix Q as a product of elementary
!&gt;            reflectors, and the elements above the first superdiagonal,
!&gt;            with the array TAUP, represent the unitary matrix P as
!&gt;            a product of elementary reflectors;
!&gt;          if m &lt; n, the diagonal and the first subdiagonal are
!&gt;            overwritten with the lower bidiagonal matrix B; the
!&gt;            elements below the first subdiagonal, with the array TAUQ,
!&gt;            represent the unitary matrix Q as a product of
!&gt;            elementary reflectors, and the elements above the diagonal,
!&gt;            with the array TAUP, represent the unitary matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (min(M,N)-1)
!&gt;          The off-diagonal elements of the bidiagonal matrix B:
!&gt;          if m &gt;= n, E(i) = A(i,i+1) for i = 1,2,...,n-1;
!&gt;          if m &lt; n, E(i) = A(i+1,i) for i = 1,2,...,m-1.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is COMPLEX array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is COMPLEX array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix P. See Further Details.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MAX(M,N), otherwise.
!&gt;          For optimum performance LWORK &gt;= (M+N)*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;  If m &gt;= n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n)  and  P = G(1) G(2) . . . G(n-1)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**H  and G(i) = I - taup * u * u**H
!&gt;
!&gt;  where tauq and taup are complex scalars, and v and u are complex
!&gt;  vectors; v(1:i-1) = 0, v(i) = 1, and v(i+1:m) is stored on exit in
!&gt;  A(i+1:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+2:n) is stored on exit in
!&gt;  A(i,i+2:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(m-1)  and  P = G(1) G(2) . . . G(m)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**H  and G(i) = I - taup * u * u**H
!&gt;
!&gt;  where tauq and taup are complex scalars, and v and u are complex
!&gt;  vectors; v(1:i) = 0, v(i+1) = 1, and v(i+2:m) is stored on exit in
!&gt;  A(i+2:m,i); u(1:i-1) = 0, u(i) = 1, and u(i+1:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  d   e   u1  u1  u1 )           (  d   u1  u1  u1  u1  u1 )
!&gt;    (  v1  d   e   u2  u2 )           (  e   d   u2  u2  u2  u2 )
!&gt;    (  v1  v2  d   e   u3 )           (  v1  e   d   u3  u3  u3 )
!&gt;    (  v1  v2  v3  d   e  )           (  v1  v2  e   d   u4  u4 )
!&gt;    (  v1  v2  v3  v4  d  )           (  v1  v2  v3  e   d   u5 )
!&gt;    (  v1  v2  v3  v4  v5 )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of B, vi
!&gt;  denotes an element of the vector defining H(i), and ui an element of
!&gt;  the vector defining G(i).
!&gt; </pre> <h3>subroutine dgebrd (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) tauq, double precision, dimension( * ) taup, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGEBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEBRD reduces a general real M-by-N matrix A to upper or lower
!&gt; bidiagonal form B by an orthogonal transformation: Q**T * A * P = B.
!&gt;
!&gt; If m &gt;= n, B is upper bidiagonal; if m &lt; n, B is lower bidiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N general matrix to be reduced.
!&gt;          On exit,
!&gt;          if m &gt;= n, the diagonal and the first superdiagonal are
!&gt;            overwritten with the upper bidiagonal matrix B; the
!&gt;            elements below the diagonal, with the array TAUQ, represent
!&gt;            the orthogonal matrix Q as a product of elementary
!&gt;            reflectors, and the elements above the first superdiagonal,
!&gt;            with the array TAUP, represent the orthogonal matrix P as
!&gt;            a product of elementary reflectors;
!&gt;          if m &lt; n, the diagonal and the first subdiagonal are
!&gt;            overwritten with the lower bidiagonal matrix B; the
!&gt;            elements below the first subdiagonal, with the array TAUQ,
!&gt;            represent the orthogonal matrix Q as a product of
!&gt;            elementary reflectors, and the elements above the diagonal,
!&gt;            with the array TAUP, represent the orthogonal matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (min(M,N)-1)
!&gt;          The off-diagonal elements of the bidiagonal matrix B:
!&gt;          if m &gt;= n, E(i) = A(i,i+1) for i = 1,2,...,n-1;
!&gt;          if m &lt; n, E(i) = A(i+1,i) for i = 1,2,...,m-1.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix P. See Further Details.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MAX(M,N), otherwise.
!&gt;          For optimum performance LWORK &gt;= (M+N)*NB, where NB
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
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;  If m &gt;= n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n)  and  P = G(1) G(2) . . . G(n-1)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**T  and G(i) = I - taup * u * u**T
!&gt;
!&gt;  where tauq and taup are real scalars, and v and u are real vectors;
!&gt;  v(1:i-1) = 0, v(i) = 1, and v(i+1:m) is stored on exit in A(i+1:m,i);
!&gt;  u(1:i) = 0, u(i+1) = 1, and u(i+2:n) is stored on exit in A(i,i+2:n);
!&gt;  tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(m-1)  and  P = G(1) G(2) . . . G(m)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**T  and G(i) = I - taup * u * u**T
!&gt;
!&gt;  where tauq and taup are real scalars, and v and u are real vectors;
!&gt;  v(1:i) = 0, v(i+1) = 1, and v(i+2:m) is stored on exit in A(i+2:m,i);
!&gt;  u(1:i-1) = 0, u(i) = 1, and u(i+1:n) is stored on exit in A(i,i+1:n);
!&gt;  tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  d   e   u1  u1  u1 )           (  d   u1  u1  u1  u1  u1 )
!&gt;    (  v1  d   e   u2  u2 )           (  e   d   u2  u2  u2  u2 )
!&gt;    (  v1  v2  d   e   u3 )           (  v1  e   d   u3  u3  u3 )
!&gt;    (  v1  v2  v3  d   e  )           (  v1  v2  e   d   u4  u4 )
!&gt;    (  v1  v2  v3  v4  d  )           (  v1  v2  v3  e   d   u5 )
!&gt;    (  v1  v2  v3  v4  v5 )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of B, vi
!&gt;  denotes an element of the vector defining H(i), and ui an element of
!&gt;  the vector defining G(i).
!&gt; </pre> <h3>subroutine sgebrd (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) tauq, real, dimension( * ) taup, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGEBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEBRD reduces a general real M-by-N matrix A to upper or lower
!&gt; bidiagonal form B by an orthogonal transformation: Q**T * A * P = B.
!&gt;
!&gt; If m &gt;= n, B is upper bidiagonal; if m &lt; n, B is lower bidiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N general matrix to be reduced.
!&gt;          On exit,
!&gt;          if m &gt;= n, the diagonal and the first superdiagonal are
!&gt;            overwritten with the upper bidiagonal matrix B; the
!&gt;            elements below the diagonal, with the array TAUQ, represent
!&gt;            the orthogonal matrix Q as a product of elementary
!&gt;            reflectors, and the elements above the first superdiagonal,
!&gt;            with the array TAUP, represent the orthogonal matrix P as
!&gt;            a product of elementary reflectors;
!&gt;          if m &lt; n, the diagonal and the first subdiagonal are
!&gt;            overwritten with the lower bidiagonal matrix B; the
!&gt;            elements below the first subdiagonal, with the array TAUQ,
!&gt;            represent the orthogonal matrix Q as a product of
!&gt;            elementary reflectors, and the elements above the diagonal,
!&gt;            with the array TAUP, represent the orthogonal matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (min(M,N)-1)
!&gt;          The off-diagonal elements of the bidiagonal matrix B:
!&gt;          if m &gt;= n, E(i) = A(i,i+1) for i = 1,2,...,n-1;
!&gt;          if m &lt; n, E(i) = A(i+1,i) for i = 1,2,...,m-1.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is REAL array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is REAL array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix P. See Further Details.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MAX(M,N), otherwise.
!&gt;          For optimum performance LWORK &gt;= (M+N)*NB, where NB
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
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;  If m &gt;= n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n)  and  P = G(1) G(2) . . . G(n-1)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**T  and G(i) = I - taup * u * u**T
!&gt;
!&gt;  where tauq and taup are real scalars, and v and u are real vectors;
!&gt;  v(1:i-1) = 0, v(i) = 1, and v(i+1:m) is stored on exit in A(i+1:m,i);
!&gt;  u(1:i) = 0, u(i+1) = 1, and u(i+2:n) is stored on exit in A(i,i+2:n);
!&gt;  tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(m-1)  and  P = G(1) G(2) . . . G(m)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**T  and G(i) = I - taup * u * u**T
!&gt;
!&gt;  where tauq and taup are real scalars, and v and u are real vectors;
!&gt;  v(1:i) = 0, v(i+1) = 1, and v(i+2:m) is stored on exit in A(i+2:m,i);
!&gt;  u(1:i-1) = 0, u(i) = 1, and u(i+1:n) is stored on exit in A(i,i+1:n);
!&gt;  tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  d   e   u1  u1  u1 )           (  d   u1  u1  u1  u1  u1 )
!&gt;    (  v1  d   e   u2  u2 )           (  e   d   u2  u2  u2  u2 )
!&gt;    (  v1  v2  d   e   u3 )           (  v1  e   d   u3  u3  u3 )
!&gt;    (  v1  v2  v3  d   e  )           (  v1  v2  e   d   u4  u4 )
!&gt;    (  v1  v2  v3  v4  d  )           (  v1  v2  v3  e   d   u5 )
!&gt;    (  v1  v2  v3  v4  v5 )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of B, vi
!&gt;  denotes an element of the vector defining H(i), and ui an element of
!&gt;  the vector defining G(i).
!&gt; </pre> <h3>subroutine zgebrd (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) tauq, complex*16, dimension( * ) taup, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGEBRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEBRD reduces a general complex M-by-N matrix A to upper or lower
!&gt; bidiagonal form B by a unitary transformation: Q**H * A * P = B.
!&gt;
!&gt; If m &gt;= n, B is upper bidiagonal; if m &lt; n, B is lower bidiagonal.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N general matrix to be reduced.
!&gt;          On exit,
!&gt;          if m &gt;= n, the diagonal and the first superdiagonal are
!&gt;            overwritten with the upper bidiagonal matrix B; the
!&gt;            elements below the diagonal, with the array TAUQ, represent
!&gt;            the unitary matrix Q as a product of elementary
!&gt;            reflectors, and the elements above the first superdiagonal,
!&gt;            with the array TAUP, represent the unitary matrix P as
!&gt;            a product of elementary reflectors;
!&gt;          if m &lt; n, the diagonal and the first subdiagonal are
!&gt;            overwritten with the lower bidiagonal matrix B; the
!&gt;            elements below the first subdiagonal, with the array TAUQ,
!&gt;            represent the unitary matrix Q as a product of
!&gt;            elementary reflectors, and the elements above the diagonal,
!&gt;            with the array TAUP, represent the unitary matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The diagonal elements of the bidiagonal matrix B:
!&gt;          D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (min(M,N)-1)
!&gt;          The off-diagonal elements of the bidiagonal matrix B:
!&gt;          if m &gt;= n, E(i) = A(i,i+1) for i = 1,2,...,n-1;
!&gt;          if m &lt; n, E(i) = A(i+1,i) for i = 1,2,...,m-1.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is COMPLEX*16 array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is COMPLEX*16 array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix P. See Further Details.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MAX(M,N), otherwise.
!&gt;          For optimum performance LWORK &gt;= (M+N)*NB, where NB
!&gt;          is the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;  If m &gt;= n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(n)  and  P = G(1) G(2) . . . G(n-1)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**H  and G(i) = I - taup * u * u**H
!&gt;
!&gt;  where tauq and taup are complex scalars, and v and u are complex
!&gt;  vectors; v(1:i-1) = 0, v(i) = 1, and v(i+1:m) is stored on exit in
!&gt;  A(i+1:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+2:n) is stored on exit in
!&gt;  A(i,i+2:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n,
!&gt;
!&gt;     Q = H(1) H(2) . . . H(m-1)  and  P = G(1) G(2) . . . G(m)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**H  and G(i) = I - taup * u * u**H
!&gt;
!&gt;  where tauq and taup are complex scalars, and v and u are complex
!&gt;  vectors; v(1:i) = 0, v(i+1) = 1, and v(i+2:m) is stored on exit in
!&gt;  A(i+2:m,i); u(1:i-1) = 0, u(i) = 1, and u(i+1:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  d   e   u1  u1  u1 )           (  d   u1  u1  u1  u1  u1 )
!&gt;    (  v1  d   e   u2  u2 )           (  e   d   u2  u2  u2  u2 )
!&gt;    (  v1  v2  d   e   u3 )           (  v1  e   d   u3  u3  u3 )
!&gt;    (  v1  v2  v3  d   e  )           (  v1  v2  e   d   u4  u4 )
!&gt;    (  v1  v2  v3  v4  d  )           (  v1  v2  v3  e   d   u5 )
!&gt;    (  v1  v2  v3  v4  v5 )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of B, vi
!&gt;  denotes an element of the vector defining H(i), and ui an element of
!&gt;  the vector defining G(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
