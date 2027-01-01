---
title: "ggsvp3(3)"
name: "ggsvp3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggsvp3/"
description: "ggsvp3 – ggsvp3: step in ggsvd"
---

<p>ggsvp3 – ggsvp3: step in ggsvd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggsvp3 (jobu, jobv, jobq, m, p, n, a, lda, b, ldb, tola, tolb, k, l, u, ldu, v, ldv, q, ldq, iwork, rwork, tau, work, lwork, info) CGGSVP3 subroutine dggsvp3 (jobu, jobv, jobq, m, p, n, a, lda, b, ldb, tola, tolb, k, l, u, ldu, v, ldv, q, ldq, iwork, tau, work, lwork, info) DGGSVP3 subroutine sggsvp3 (jobu, jobv, jobq, m, p, n, a, lda, b, ldb, tola, tolb, k, l, u, ldu, v, ldv, q, ldq, iwork, tau, work, lwork, info) SGGSVP3 subroutine zggsvp3 (jobu, jobv, jobq, m, p, n, a, lda, b, ldb, tola, tolb, k, l, u, ldu, v, ldv, q, ldq, iwork, rwork, tau, work, lwork, info) ZGGSVP3</p> <h2>Function Documentation</h2> <h3>subroutine cggsvp3 (character jobu, character jobv, character jobq, integer m, integer p, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, real tola, real tolb, integer k, integer l, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) iwork, real, dimension( * ) rwork, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGGSVP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGSVP3 computes unitary matrices U, V and Q such that
!&gt;
!&gt;                    N-K-L  K    L
!&gt;  U**H*A*Q =     K ( 0    A12  A13 )  if M-K-L &gt;= 0;
!&gt;                 L ( 0     0   A23 )
!&gt;             M-K-L ( 0     0    0  )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;         =     K ( 0    A12  A13 )  if M-K-L &lt; 0;
!&gt;             M-K ( 0     0   A23 )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;  V**H*B*Q =   L ( 0     0   B13 )
!&gt;             P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.  K+L = the effective
!&gt; numerical rank of the (M+P)-by-N matrix (A**H,B**H)**H.
!&gt;
!&gt; This decomposition is the preprocessing step for computing the
!&gt; Generalized Singular Value Decomposition (GSVD), see subroutine
!&gt; CGGSVD3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  Unitary matrix U is computed;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  Unitary matrix V is computed;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Unitary matrix Q is computed;
!&gt;          = 'N':  Q is not computed.
!&gt; </pre>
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
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular (or trapezoidal) matrix
!&gt;          described in the Purpose section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains the triangular matrix described in
!&gt;          the Purpose section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TOLA</i></p>

<pre>!&gt;          TOLA is REAL
!&gt; </pre>
<p><i>TOLB</i></p>

<pre>!&gt;          TOLB is REAL
!&gt;
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          numerical rank of matrix B and a subblock of A. Generally,
!&gt;          they are set to
!&gt;             TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;             TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose section.
!&gt;          K + L = effective numerical rank of (A**H,B**H)**H.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the unitary matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the unitary matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the unitary matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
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
!&gt;  The subroutine uses LAPACK subroutine CGEQP3 for the QR factorization
!&gt;  with column pivoting to detect the effective numerical rank of the
!&gt;  a matrix. It may be replaced by a better rank determination strategy.
!&gt;
!&gt;  CGGSVP3 replaces the deprecated subroutine CGGSVP.
!&gt;
!&gt; </pre> <h3>subroutine dggsvp3 (character jobu, character jobv, character jobq, integer m, integer p, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision tola, double precision tolb, integer k, integer l, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) iwork, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGGSVP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGSVP3 computes orthogonal matrices U, V and Q such that
!&gt;
!&gt;                    N-K-L  K    L
!&gt;  U**T*A*Q =     K ( 0    A12  A13 )  if M-K-L &gt;= 0;
!&gt;                 L ( 0     0   A23 )
!&gt;             M-K-L ( 0     0    0  )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;         =     K ( 0    A12  A13 )  if M-K-L &lt; 0;
!&gt;             M-K ( 0     0   A23 )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;  V**T*B*Q =   L ( 0     0   B13 )
!&gt;             P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.  K+L = the effective
!&gt; numerical rank of the (M+P)-by-N matrix (A**T,B**T)**T.
!&gt;
!&gt; This decomposition is the preprocessing step for computing the
!&gt; Generalized Singular Value Decomposition (GSVD), see subroutine
!&gt; DGGSVD3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  Orthogonal matrix U is computed;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  Orthogonal matrix V is computed;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Orthogonal matrix Q is computed;
!&gt;          = 'N':  Q is not computed.
!&gt; </pre>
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
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular (or trapezoidal) matrix
!&gt;          described in the Purpose section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains the triangular matrix described in
!&gt;          the Purpose section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TOLA</i></p>

<pre>!&gt;          TOLA is DOUBLE PRECISION
!&gt; </pre>
<p><i>TOLB</i></p>

<pre>!&gt;          TOLB is DOUBLE PRECISION
!&gt;
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          numerical rank of matrix B and a subblock of A. Generally,
!&gt;          they are set to
!&gt;             TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;             TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose section.
!&gt;          K + L = effective numerical rank of (A**T,B**T)**T.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the orthogonal matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the orthogonal matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the orthogonal matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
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
!&gt;  The subroutine uses LAPACK subroutine DGEQP3 for the QR factorization
!&gt;  with column pivoting to detect the effective numerical rank of the
!&gt;  a matrix. It may be replaced by a better rank determination strategy.
!&gt;
!&gt;  DGGSVP3 replaces the deprecated subroutine DGGSVP.
!&gt;
!&gt; </pre> <h3>subroutine sggsvp3 (character jobu, character jobv, character jobq, integer m, integer p, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real tola, real tolb, integer k, integer l, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) iwork, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGGSVP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGSVP3 computes orthogonal matrices U, V and Q such that
!&gt;
!&gt;                    N-K-L  K    L
!&gt;  U**T*A*Q =     K ( 0    A12  A13 )  if M-K-L &gt;= 0;
!&gt;                 L ( 0     0   A23 )
!&gt;             M-K-L ( 0     0    0  )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;         =     K ( 0    A12  A13 )  if M-K-L &lt; 0;
!&gt;             M-K ( 0     0   A23 )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;  V**T*B*Q =   L ( 0     0   B13 )
!&gt;             P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.  K+L = the effective
!&gt; numerical rank of the (M+P)-by-N matrix (A**T,B**T)**T.
!&gt;
!&gt; This decomposition is the preprocessing step for computing the
!&gt; Generalized Singular Value Decomposition (GSVD), see subroutine
!&gt; SGGSVD3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  Orthogonal matrix U is computed;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  Orthogonal matrix V is computed;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Orthogonal matrix Q is computed;
!&gt;          = 'N':  Q is not computed.
!&gt; </pre>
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
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular (or trapezoidal) matrix
!&gt;          described in the Purpose section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains the triangular matrix described in
!&gt;          the Purpose section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TOLA</i></p>

<pre>!&gt;          TOLA is REAL
!&gt; </pre>
<p><i>TOLB</i></p>

<pre>!&gt;          TOLB is REAL
!&gt;
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          numerical rank of matrix B and a subblock of A. Generally,
!&gt;          they are set to
!&gt;             TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;             TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose section.
!&gt;          K + L = effective numerical rank of (A**T,B**T)**T.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the orthogonal matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the orthogonal matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the orthogonal matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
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
!&gt;  The subroutine uses LAPACK subroutine SGEQP3 for the QR factorization
!&gt;  with column pivoting to detect the effective numerical rank of the
!&gt;  a matrix. It may be replaced by a better rank determination strategy.
!&gt;
!&gt;  SGGSVP3 replaces the deprecated subroutine SGGSVP.
!&gt;
!&gt; </pre> <h3>subroutine zggsvp3 (character jobu, character jobv, character jobq, integer m, integer p, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, double precision tola, double precision tolb, integer k, integer l, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) iwork, double precision, dimension( * ) rwork, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGGSVP3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGSVP3 computes unitary matrices U, V and Q such that
!&gt;
!&gt;                    N-K-L  K    L
!&gt;  U**H*A*Q =     K ( 0    A12  A13 )  if M-K-L &gt;= 0;
!&gt;                 L ( 0     0   A23 )
!&gt;             M-K-L ( 0     0    0  )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;         =     K ( 0    A12  A13 )  if M-K-L &lt; 0;
!&gt;             M-K ( 0     0   A23 )
!&gt;
!&gt;                  N-K-L  K    L
!&gt;  V**H*B*Q =   L ( 0     0   B13 )
!&gt;             P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.  K+L = the effective
!&gt; numerical rank of the (M+P)-by-N matrix (A**H,B**H)**H.
!&gt;
!&gt; This decomposition is the preprocessing step for computing the
!&gt; Generalized Singular Value Decomposition (GSVD), see subroutine
!&gt; ZGGSVD3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  Unitary matrix U is computed;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  Unitary matrix V is computed;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Unitary matrix Q is computed;
!&gt;          = 'N':  Q is not computed.
!&gt; </pre>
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
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular (or trapezoidal) matrix
!&gt;          described in the Purpose section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains the triangular matrix described in
!&gt;          the Purpose section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>TOLA</i></p>

<pre>!&gt;          TOLA is DOUBLE PRECISION
!&gt; </pre>
<p><i>TOLB</i></p>

<pre>!&gt;          TOLB is DOUBLE PRECISION
!&gt;
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          numerical rank of matrix B and a subblock of A. Generally,
!&gt;          they are set to
!&gt;             TOLA = MAX(M,N)*norm(A)*MAZHEPS,
!&gt;             TOLB = MAX(P,N)*norm(B)*MAZHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose section.
!&gt;          K + L = effective numerical rank of (A**H,B**H)**H.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the unitary matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the unitary matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the unitary matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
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
!&gt;  The subroutine uses LAPACK subroutine ZGEQP3 for the QR factorization
!&gt;  with column pivoting to detect the effective numerical rank of the
!&gt;  a matrix. It may be replaced by a better rank determination strategy.
!&gt;
!&gt;  ZGGSVP3 replaces the deprecated subroutine ZGGSVP.
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
