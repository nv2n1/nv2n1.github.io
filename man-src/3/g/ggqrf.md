---
title: "ggqrf(3)"
name: "ggqrf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggqrf/"
description: "ggqrf – ggqrf: Generalized QR factor"
---

<p>ggqrf – ggqrf: Generalized QR factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggqrf (n, m, p, a, lda, taua, b, ldb, taub, work, lwork, info) CGGQRF subroutine dggqrf (n, m, p, a, lda, taua, b, ldb, taub, work, lwork, info) DGGQRF subroutine sggqrf (n, m, p, a, lda, taua, b, ldb, taub, work, lwork, info) SGGQRF subroutine zggqrf (n, m, p, a, lda, taua, b, ldb, taub, work, lwork, info) ZGGQRF</p> <h2>Function Documentation</h2> <h3>subroutine cggqrf (integer n, integer m, integer p, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) taua, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) taub, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGGQRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGQRF computes a generalized QR factorization of an N-by-M matrix A
!&gt; and an N-by-P matrix B:
!&gt;
!&gt;             A = Q*R,        B = Q*T*Z,
!&gt;
!&gt; where Q is an N-by-N unitary matrix, Z is a P-by-P unitary matrix,
!&gt; and R and T assume one of the forms:
!&gt;
!&gt; if N &gt;= M,  R = ( R11 ) M  ,   or if N &lt; M,  R = ( R11  R12 ) N,
!&gt;                 (  0  ) N-M                         N   M-N
!&gt;                    M
!&gt;
!&gt; where R11 is upper triangular, and
!&gt;
!&gt; if N &lt;= P,  T = ( 0  T12 ) N,   or if N &gt; P,  T = ( T11 ) N-P,
!&gt;                  P-N  N                           ( T21 ) P
!&gt;                                                      P
!&gt;
!&gt; where T12 or T21 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GQR factorization
!&gt; of A and B implicitly gives the QR factorization of inv(B)*A:
!&gt;
!&gt;              inv(B)*A = Z**H * (inv(T)*R)
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z' denotes the
!&gt; conjugate transpose of matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(N,M)-by-M upper trapezoidal matrix R (R is
!&gt;          upper triangular if N &gt;= M); the elements below the diagonal,
!&gt;          with the array TAUA, represent the unitary matrix Q as a
!&gt;          product of min(N,M) elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is COMPLEX array, dimension (min(N,M))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)-th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T; the remaining
!&gt;          elements, with the array TAUB, represent the unitary
!&gt;          matrix Z as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is COMPLEX array, dimension (min(N,P))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Z (see Further Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N,M,P).
!&gt;          For optimum performance LWORK &gt;= max(N,M,P)*max(NB1,NB2,NB3),
!&gt;          where NB1 is the optimal blocksize for the QR factorization
!&gt;          of an N-by-M matrix, NB2 is the optimal blocksize for the
!&gt;          RQ factorization of an N-by-P matrix, and NB3 is the optimal
!&gt;          blocksize for a call of CUNMQR.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(n,m).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**H
!&gt;
!&gt;  where taua is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine CUNGQR.
!&gt;  To use Q to update another matrix, use LAPACK subroutine CUNMQR.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(n,p).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**H
!&gt;
!&gt;  where taub is a complex scalar, and v is a complex vector with
!&gt;  v(p-k+i+1:p) = 0 and v(p-k+i) = 1; v(1:p-k+i-1) is stored on exit in
!&gt;  B(n-k+i,1:p-k+i-1), and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine CUNGRQ.
!&gt;  To use Z to update another matrix, use LAPACK subroutine CUNMRQ.
!&gt; </pre> <h3>subroutine dggqrf (integer n, integer m, integer p, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) taua, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) taub, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGGQRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGQRF computes a generalized QR factorization of an N-by-M matrix A
!&gt; and an N-by-P matrix B:
!&gt;
!&gt;             A = Q*R,        B = Q*T*Z,
!&gt;
!&gt; where Q is an N-by-N orthogonal matrix, Z is a P-by-P orthogonal
!&gt; matrix, and R and T assume one of the forms:
!&gt;
!&gt; if N &gt;= M,  R = ( R11 ) M  ,   or if N &lt; M,  R = ( R11  R12 ) N,
!&gt;                 (  0  ) N-M                         N   M-N
!&gt;                    M
!&gt;
!&gt; where R11 is upper triangular, and
!&gt;
!&gt; if N &lt;= P,  T = ( 0  T12 ) N,   or if N &gt; P,  T = ( T11 ) N-P,
!&gt;                  P-N  N                           ( T21 ) P
!&gt;                                                      P
!&gt;
!&gt; where T12 or T21 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GQR factorization
!&gt; of A and B implicitly gives the QR factorization of inv(B)*A:
!&gt;
!&gt;              inv(B)*A = Z**T*(inv(T)*R)
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**T denotes the
!&gt; transpose of the matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(N,M)-by-M upper trapezoidal matrix R (R is
!&gt;          upper triangular if N &gt;= M); the elements below the diagonal,
!&gt;          with the array TAUA, represent the orthogonal matrix Q as a
!&gt;          product of min(N,M) elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is DOUBLE PRECISION array, dimension (min(N,M))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)-th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T; the remaining
!&gt;          elements, with the array TAUB, represent the orthogonal
!&gt;          matrix Z as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is DOUBLE PRECISION array, dimension (min(N,P))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Z (see Further Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N,M,P).
!&gt;          For optimum performance LWORK &gt;= max(N,M,P)*max(NB1,NB2,NB3),
!&gt;          where NB1 is the optimal blocksize for the QR factorization
!&gt;          of an N-by-M matrix, NB2 is the optimal blocksize for the
!&gt;          RQ factorization of an N-by-P matrix, and NB3 is the optimal
!&gt;          blocksize for a call of DORMQR.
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
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(n,m).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**T
!&gt;
!&gt;  where taua is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine DORGQR.
!&gt;  To use Q to update another matrix, use LAPACK subroutine DORMQR.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(n,p).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**T
!&gt;
!&gt;  where taub is a real scalar, and v is a real vector with
!&gt;  v(p-k+i+1:p) = 0 and v(p-k+i) = 1; v(1:p-k+i-1) is stored on exit in
!&gt;  B(n-k+i,1:p-k+i-1), and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine DORGRQ.
!&gt;  To use Z to update another matrix, use LAPACK subroutine DORMRQ.
!&gt; </pre> <h3>subroutine sggqrf (integer n, integer m, integer p, real, dimension( lda, * ) a, integer lda, real, dimension( * ) taua, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) taub, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGGQRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGQRF computes a generalized QR factorization of an N-by-M matrix A
!&gt; and an N-by-P matrix B:
!&gt;
!&gt;             A = Q*R,        B = Q*T*Z,
!&gt;
!&gt; where Q is an N-by-N orthogonal matrix, Z is a P-by-P orthogonal
!&gt; matrix, and R and T assume one of the forms:
!&gt;
!&gt; if N &gt;= M,  R = ( R11 ) M  ,   or if N &lt; M,  R = ( R11  R12 ) N,
!&gt;                 (  0  ) N-M                         N   M-N
!&gt;                    M
!&gt;
!&gt; where R11 is upper triangular, and
!&gt;
!&gt; if N &lt;= P,  T = ( 0  T12 ) N,   or if N &gt; P,  T = ( T11 ) N-P,
!&gt;                  P-N  N                           ( T21 ) P
!&gt;                                                      P
!&gt;
!&gt; where T12 or T21 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GQR factorization
!&gt; of A and B implicitly gives the QR factorization of inv(B)*A:
!&gt;
!&gt;              inv(B)*A = Z**T*(inv(T)*R)
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**T denotes the
!&gt; transpose of the matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(N,M)-by-M upper trapezoidal matrix R (R is
!&gt;          upper triangular if N &gt;= M); the elements below the diagonal,
!&gt;          with the array TAUA, represent the orthogonal matrix Q as a
!&gt;          product of min(N,M) elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is REAL array, dimension (min(N,M))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)-th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T; the remaining
!&gt;          elements, with the array TAUB, represent the orthogonal
!&gt;          matrix Z as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is REAL array, dimension (min(N,P))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Z (see Further Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N,M,P).
!&gt;          For optimum performance LWORK &gt;= max(N,M,P)*max(NB1,NB2,NB3),
!&gt;          where NB1 is the optimal blocksize for the QR factorization
!&gt;          of an N-by-M matrix, NB2 is the optimal blocksize for the
!&gt;          RQ factorization of an N-by-P matrix, and NB3 is the optimal
!&gt;          blocksize for a call of SORMQR.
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
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(n,m).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**T
!&gt;
!&gt;  where taua is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine SORGQR.
!&gt;  To use Q to update another matrix, use LAPACK subroutine SORMQR.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(n,p).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**T
!&gt;
!&gt;  where taub is a real scalar, and v is a real vector with
!&gt;  v(p-k+i+1:p) = 0 and v(p-k+i) = 1; v(1:p-k+i-1) is stored on exit in
!&gt;  B(n-k+i,1:p-k+i-1), and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine SORGRQ.
!&gt;  To use Z to update another matrix, use LAPACK subroutine SORMRQ.
!&gt; </pre> <h3>subroutine zggqrf (integer n, integer m, integer p, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) taua, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) taub, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGGQRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGQRF computes a generalized QR factorization of an N-by-M matrix A
!&gt; and an N-by-P matrix B:
!&gt;
!&gt;             A = Q*R,        B = Q*T*Z,
!&gt;
!&gt; where Q is an N-by-N unitary matrix, Z is a P-by-P unitary matrix,
!&gt; and R and T assume one of the forms:
!&gt;
!&gt; if N &gt;= M,  R = ( R11 ) M  ,   or if N &lt; M,  R = ( R11  R12 ) N,
!&gt;                 (  0  ) N-M                         N   M-N
!&gt;                    M
!&gt;
!&gt; where R11 is upper triangular, and
!&gt;
!&gt; if N &lt;= P,  T = ( 0  T12 ) N,   or if N &gt; P,  T = ( T11 ) N-P,
!&gt;                  P-N  N                           ( T21 ) P
!&gt;                                                      P
!&gt;
!&gt; where T12 or T21 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GQR factorization
!&gt; of A and B implicitly gives the QR factorization of inv(B)*A:
!&gt;
!&gt;              inv(B)*A = Z**H * (inv(T)*R)
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**H denotes the
!&gt; conjugate transpose of matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of columns of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,M)
!&gt;          On entry, the N-by-M matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(N,M)-by-M upper trapezoidal matrix R (R is
!&gt;          upper triangular if N &gt;= M); the elements below the diagonal,
!&gt;          with the array TAUA, represent the unitary matrix Q as a
!&gt;          product of min(N,M) elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is COMPLEX*16 array, dimension (min(N,M))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,P)
!&gt;          On entry, the N-by-P matrix B.
!&gt;          On exit, if N &lt;= P, the upper triangle of the subarray
!&gt;          B(1:N,P-N+1:P) contains the N-by-N upper triangular matrix T;
!&gt;          if N &gt; P, the elements on and above the (N-P)-th subdiagonal
!&gt;          contain the N-by-P upper trapezoidal matrix T; the remaining
!&gt;          elements, with the array TAUB, represent the unitary
!&gt;          matrix Z as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is COMPLEX*16 array, dimension (min(N,P))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Z (see Further Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N,M,P).
!&gt;          For optimum performance LWORK &gt;= max(N,M,P)*max(NB1,NB2,NB3),
!&gt;          where NB1 is the optimal blocksize for the QR factorization
!&gt;          of an N-by-M matrix, NB2 is the optimal blocksize for the
!&gt;          RQ factorization of an N-by-P matrix, and NB3 is the optimal
!&gt;          blocksize for a call of ZUNMQR.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(n,m).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**H
!&gt;
!&gt;  where taua is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:n) is stored on exit in A(i+1:n,i),
!&gt;  and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine ZUNGQR.
!&gt;  To use Q to update another matrix, use LAPACK subroutine ZUNMQR.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(n,p).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**H
!&gt;
!&gt;  where taub is a complex scalar, and v is a complex vector with
!&gt;  v(p-k+i+1:p) = 0 and v(p-k+i) = 1; v(1:p-k+i-1) is stored on exit in
!&gt;  B(n-k+i,1:p-k+i-1), and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine ZUNGRQ.
!&gt;  To use Z to update another matrix, use LAPACK subroutine ZUNMRQ.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
