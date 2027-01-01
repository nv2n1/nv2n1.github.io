---
title: "ggrqf(3)"
name: "ggrqf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggrqf/"
description: "ggrqf – ggrqf: Generalized RQ factor"
---

<p>ggrqf – ggrqf: Generalized RQ factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggrqf (m, p, n, a, lda, taua, b, ldb, taub, work, lwork, info) CGGRQF subroutine dggrqf (m, p, n, a, lda, taua, b, ldb, taub, work, lwork, info) DGGRQF subroutine sggrqf (m, p, n, a, lda, taua, b, ldb, taub, work, lwork, info) SGGRQF subroutine zggrqf (m, p, n, a, lda, taua, b, ldb, taub, work, lwork, info) ZGGRQF</p> <h2>Function Documentation</h2> <h3>subroutine cggrqf (integer m, integer p, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) taua, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) taub, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGGRQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGRQF computes a generalized RQ factorization of an M-by-N matrix A
!&gt; and a P-by-N matrix B:
!&gt;
!&gt;             A = R*Q,        B = Z*T*Q,
!&gt;
!&gt; where Q is an N-by-N unitary matrix, Z is a P-by-P unitary
!&gt; matrix, and R and T assume one of the forms:
!&gt;
!&gt; if M &lt;= N,  R = ( 0  R12 ) M,   or if M &gt; N,  R = ( R11 ) M-N,
!&gt;                  N-M  M                           ( R21 ) N
!&gt;                                                      N
!&gt;
!&gt; where R12 or R21 is upper triangular, and
!&gt;
!&gt; if P &gt;= N,  T = ( T11 ) N  ,   or if P &lt; N,  T = ( T11  T12 ) P,
!&gt;                 (  0  ) P-N                         P   N-P
!&gt;                    N
!&gt;
!&gt; where T11 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GRQ factorization
!&gt; of A and B implicitly gives the RQ factorization of A*inv(B):
!&gt;
!&gt;              A*inv(B) = (R*inv(T))*Z**H
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**H denotes the
!&gt; conjugate transpose of the matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, if M &lt;= N, the upper triangle of the subarray
!&gt;          A(1:M,N-M+1:N) contains the M-by-M upper triangular matrix R;
!&gt;          if M &gt; N, the elements on and above the (M-N)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAUA, represent the unitary
!&gt;          matrix Q as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is COMPLEX array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(P,N)-by-N upper trapezoidal matrix T (T is
!&gt;          upper triangular if P &gt;= N); the elements below the diagonal,
!&gt;          with the array TAUB, represent the unitary matrix Z as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is COMPLEX array, dimension (min(P,N))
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
!&gt;          where NB1 is the optimal blocksize for the RQ factorization
!&gt;          of an M-by-N matrix, NB2 is the optimal blocksize for the
!&gt;          QR factorization of a P-by-N matrix, and NB3 is the optimal
!&gt;          blocksize for a call of CUNMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO=-i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**H
!&gt;
!&gt;  where taua is a complex scalar, and v is a complex vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; v(1:n-k+i-1) is stored on exit in
!&gt;  A(m-k+i,1:n-k+i-1), and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine CUNGRQ.
!&gt;  To use Q to update another matrix, use LAPACK subroutine CUNMRQ.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(p,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**H
!&gt;
!&gt;  where taub is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:p) is stored on exit in B(i+1:p,i),
!&gt;  and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine CUNGQR.
!&gt;  To use Z to update another matrix, use LAPACK subroutine CUNMQR.
!&gt; </pre> <h3>subroutine dggrqf (integer m, integer p, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) taua, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) taub, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGGRQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGRQF computes a generalized RQ factorization of an M-by-N matrix A
!&gt; and a P-by-N matrix B:
!&gt;
!&gt;             A = R*Q,        B = Z*T*Q,
!&gt;
!&gt; where Q is an N-by-N orthogonal matrix, Z is a P-by-P orthogonal
!&gt; matrix, and R and T assume one of the forms:
!&gt;
!&gt; if M &lt;= N,  R = ( 0  R12 ) M,   or if M &gt; N,  R = ( R11 ) M-N,
!&gt;                  N-M  M                           ( R21 ) N
!&gt;                                                      N
!&gt;
!&gt; where R12 or R21 is upper triangular, and
!&gt;
!&gt; if P &gt;= N,  T = ( T11 ) N  ,   or if P &lt; N,  T = ( T11  T12 ) P,
!&gt;                 (  0  ) P-N                         P   N-P
!&gt;                    N
!&gt;
!&gt; where T11 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GRQ factorization
!&gt; of A and B implicitly gives the RQ factorization of A*inv(B):
!&gt;
!&gt;              A*inv(B) = (R*inv(T))*Z**T
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**T denotes the
!&gt; transpose of the matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, if M &lt;= N, the upper triangle of the subarray
!&gt;          A(1:M,N-M+1:N) contains the M-by-M upper triangular matrix R;
!&gt;          if M &gt; N, the elements on and above the (M-N)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAUA, represent the orthogonal
!&gt;          matrix Q as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(P,N)-by-N upper trapezoidal matrix T (T is
!&gt;          upper triangular if P &gt;= N); the elements below the diagonal,
!&gt;          with the array TAUB, represent the orthogonal matrix Z as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is DOUBLE PRECISION array, dimension (min(P,N))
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
!&gt;          where NB1 is the optimal blocksize for the RQ factorization
!&gt;          of an M-by-N matrix, NB2 is the optimal blocksize for the
!&gt;          QR factorization of a P-by-N matrix, and NB3 is the optimal
!&gt;          blocksize for a call of DORMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INF0= -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**T
!&gt;
!&gt;  where taua is a real scalar, and v is a real vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; v(1:n-k+i-1) is stored on exit in
!&gt;  A(m-k+i,1:n-k+i-1), and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine DORGRQ.
!&gt;  To use Q to update another matrix, use LAPACK subroutine DORMRQ.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(p,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**T
!&gt;
!&gt;  where taub is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:p) is stored on exit in B(i+1:p,i),
!&gt;  and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine DORGQR.
!&gt;  To use Z to update another matrix, use LAPACK subroutine DORMQR.
!&gt; </pre> <h3>subroutine sggrqf (integer m, integer p, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) taua, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) taub, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGGRQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGRQF computes a generalized RQ factorization of an M-by-N matrix A
!&gt; and a P-by-N matrix B:
!&gt;
!&gt;             A = R*Q,        B = Z*T*Q,
!&gt;
!&gt; where Q is an N-by-N orthogonal matrix, Z is a P-by-P orthogonal
!&gt; matrix, and R and T assume one of the forms:
!&gt;
!&gt; if M &lt;= N,  R = ( 0  R12 ) M,   or if M &gt; N,  R = ( R11 ) M-N,
!&gt;                  N-M  M                           ( R21 ) N
!&gt;                                                      N
!&gt;
!&gt; where R12 or R21 is upper triangular, and
!&gt;
!&gt; if P &gt;= N,  T = ( T11 ) N  ,   or if P &lt; N,  T = ( T11  T12 ) P,
!&gt;                 (  0  ) P-N                         P   N-P
!&gt;                    N
!&gt;
!&gt; where T11 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GRQ factorization
!&gt; of A and B implicitly gives the RQ factorization of A*inv(B):
!&gt;
!&gt;              A*inv(B) = (R*inv(T))*Z**T
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**T denotes the
!&gt; transpose of the matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, if M &lt;= N, the upper triangle of the subarray
!&gt;          A(1:M,N-M+1:N) contains the M-by-M upper triangular matrix R;
!&gt;          if M &gt; N, the elements on and above the (M-N)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAUA, represent the orthogonal
!&gt;          matrix Q as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is REAL array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(P,N)-by-N upper trapezoidal matrix T (T is
!&gt;          upper triangular if P &gt;= N); the elements below the diagonal,
!&gt;          with the array TAUB, represent the orthogonal matrix Z as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is REAL array, dimension (min(P,N))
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
!&gt;          where NB1 is the optimal blocksize for the RQ factorization
!&gt;          of an M-by-N matrix, NB2 is the optimal blocksize for the
!&gt;          QR factorization of a P-by-N matrix, and NB3 is the optimal
!&gt;          blocksize for a call of SORMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INF0= -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**T
!&gt;
!&gt;  where taua is a real scalar, and v is a real vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; v(1:n-k+i-1) is stored on exit in
!&gt;  A(m-k+i,1:n-k+i-1), and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine SORGRQ.
!&gt;  To use Q to update another matrix, use LAPACK subroutine SORMRQ.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(p,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**T
!&gt;
!&gt;  where taub is a real scalar, and v is a real vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:p) is stored on exit in B(i+1:p,i),
!&gt;  and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine SORGQR.
!&gt;  To use Z to update another matrix, use LAPACK subroutine SORMQR.
!&gt; </pre> <h3>subroutine zggrqf (integer m, integer p, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) taua, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) taub, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGGRQF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGRQF computes a generalized RQ factorization of an M-by-N matrix A
!&gt; and a P-by-N matrix B:
!&gt;
!&gt;             A = R*Q,        B = Z*T*Q,
!&gt;
!&gt; where Q is an N-by-N unitary matrix, Z is a P-by-P unitary
!&gt; matrix, and R and T assume one of the forms:
!&gt;
!&gt; if M &lt;= N,  R = ( 0  R12 ) M,   or if M &gt; N,  R = ( R11 ) M-N,
!&gt;                  N-M  M                           ( R21 ) N
!&gt;                                                      N
!&gt;
!&gt; where R12 or R21 is upper triangular, and
!&gt;
!&gt; if P &gt;= N,  T = ( T11 ) N  ,   or if P &lt; N,  T = ( T11  T12 ) P,
!&gt;                 (  0  ) P-N                         P   N-P
!&gt;                    N
!&gt;
!&gt; where T11 is upper triangular.
!&gt;
!&gt; In particular, if B is square and nonsingular, the GRQ factorization
!&gt; of A and B implicitly gives the RQ factorization of A*inv(B):
!&gt;
!&gt;              A*inv(B) = (R*inv(T))*Z**H
!&gt;
!&gt; where inv(B) denotes the inverse of the matrix B, and Z**H denotes the
!&gt; conjugate transpose of the matrix Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, if M &lt;= N, the upper triangle of the subarray
!&gt;          A(1:M,N-M+1:N) contains the M-by-M upper triangular matrix R;
!&gt;          if M &gt; N, the elements on and above the (M-N)-th subdiagonal
!&gt;          contain the M-by-N upper trapezoidal matrix R; the remaining
!&gt;          elements, with the array TAUA, represent the unitary
!&gt;          matrix Q as a product of elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAUA</i></p>

<pre>!&gt;          TAUA is COMPLEX*16 array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q (see Further Details).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(P,N)-by-N upper trapezoidal matrix T (T is
!&gt;          upper triangular if P &gt;= N); the elements below the diagonal,
!&gt;          with the array TAUB, represent the unitary matrix Z as a
!&gt;          product of elementary reflectors (see Further Details).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TAUB</i></p>

<pre>!&gt;          TAUB is COMPLEX*16 array, dimension (min(P,N))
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
!&gt;          where NB1 is the optimal blocksize for the RQ factorization
!&gt;          of an M-by-N matrix, NB2 is the optimal blocksize for the
!&gt;          QR factorization of a P-by-N matrix, and NB3 is the optimal
!&gt;          blocksize for a call of ZUNMRQ.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO=-i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = min(m,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taua * v * v**H
!&gt;
!&gt;  where taua is a complex scalar, and v is a complex vector with
!&gt;  v(n-k+i+1:n) = 0 and v(n-k+i) = 1; v(1:n-k+i-1) is stored on exit in
!&gt;  A(m-k+i,1:n-k+i-1), and taua in TAUA(i).
!&gt;  To form Q explicitly, use LAPACK subroutine ZUNGRQ.
!&gt;  To use Q to update another matrix, use LAPACK subroutine ZUNMRQ.
!&gt;
!&gt;  The matrix Z is represented as a product of elementary reflectors
!&gt;
!&gt;     Z = H(1) H(2) . . . H(k), where k = min(p,n).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - taub * v * v**H
!&gt;
!&gt;  where taub is a complex scalar, and v is a complex vector with
!&gt;  v(1:i-1) = 0 and v(i) = 1; v(i+1:p) is stored on exit in B(i+1:p,i),
!&gt;  and taub in TAUB(i).
!&gt;  To form Z explicitly, use LAPACK subroutine ZUNGQR.
!&gt;  To use Z to update another matrix, use LAPACK subroutine ZUNMQR.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
