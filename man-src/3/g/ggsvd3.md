---
title: "ggsvd3(3)"
name: "ggsvd3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggsvd3/"
description: "ggsvd3 – ggsvd3: SVD, QR iteration"
---

<p>ggsvd3 – ggsvd3: SVD, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggsvd3 (jobu, jobv, jobq, m, n, p, k, l, a, lda, b, ldb, alpha, beta, u, ldu, v, ldv, q, ldq, work, lwork, rwork, iwork, info) CGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices subroutine dggsvd3 (jobu, jobv, jobq, m, n, p, k, l, a, lda, b, ldb, alpha, beta, u, ldu, v, ldv, q, ldq, work, lwork, iwork, info) DGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices subroutine sggsvd3 (jobu, jobv, jobq, m, n, p, k, l, a, lda, b, ldb, alpha, beta, u, ldu, v, ldv, q, ldq, work, lwork, iwork, info) SGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices subroutine zggsvd3 (jobu, jobv, jobq, m, n, p, k, l, a, lda, b, ldb, alpha, beta, u, ldu, v, ldv, q, ldq, work, lwork, rwork, iwork, info) ZGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine cggsvd3 (character jobu, character jobv, character jobq, integer m, integer n, integer p, integer k, integer l, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, real, dimension( * ) alpha, real, dimension( * ) beta, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> CGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGSVD3 computes the generalized singular value decomposition (GSVD)
!&gt; of an M-by-N complex matrix A and P-by-N complex matrix B:
!&gt;
!&gt;       U**H*A*Q = D1*( 0 R ),    V**H*B*Q = D2*( 0 R )
!&gt;
!&gt; where U, V and Q are unitary matrices.
!&gt; Let K+L = the effective numerical rank of the
!&gt; matrix (A**H,B**H)**H, then R is a (K+L)-by-(K+L) nonsingular upper
!&gt; triangular matrix, D1 and D2 are M-by-(K+L) and P-by-(K+L) 
!&gt; matrices and of the following structures, respectively:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                   K  L
!&gt;        D2 =   L ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                 N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 )
!&gt;             L (  0    0   R22 )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(K+L) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(K+L) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   R is stored in A(1:K+L,N-K-L+1:N) on exit.
!&gt;
!&gt; If M-K-L &lt; 0,
!&gt;
!&gt;                   K M-K K+L-M
!&gt;        D1 =   K ( I  0    0   )
!&gt;             M-K ( 0  C    0   )
!&gt;
!&gt;                     K M-K K+L-M
!&gt;        D2 =   M-K ( 0  S    0  )
!&gt;             K+L-M ( 0  0    I  )
!&gt;               P-L ( 0  0    0  )
!&gt;
!&gt;                    N-K-L  K   M-K  K+L-M
!&gt;   ( 0 R ) =     K ( 0    R11  R12  R13  )
!&gt;               M-K ( 0     0   R22  R23  )
!&gt;             K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   (R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N), and R33 is stored
!&gt;   ( 0  R22 R23 )
!&gt;   in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The routine computes C, S, R, and optionally the unitary
!&gt; transformation matrices U, V and Q.
!&gt;
!&gt; In particular, if B is an N-by-N nonsingular matrix, then the GSVD of
!&gt; A and B implicitly gives the SVD of A*inv(B):
!&gt;                      A*inv(B) = U*(D1*inv(D2))*V**H.
!&gt; If ( A**H,B**H)**H has orthonormal columns, then the GSVD of A and B is also
!&gt; equal to the CS decomposition of A and B. Furthermore, the GSVD can
!&gt; be used to derive the solution of the eigenvalue problem:
!&gt;                      A**H*A x = lambda* B**H*B x.
!&gt; In some literature, the GSVD of A and B is presented in the form
!&gt;                  U**H*A*X = ( 0 D1 ),   V**H*B*X = ( 0 D2 )
!&gt; where U and V are orthogonal and X is nonsingular, and D1 and D2 are
!&gt; ``diagonal''.  The former GSVD form can be converted to the latter
!&gt; form by taking the nonsingular matrix X as
!&gt;
!&gt;                       X = Q*(  I   0    )
!&gt;                             (  0 inv(R) )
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose.
!&gt;          K + L = effective numerical rank of (A**H,B**H)**H.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular matrix R, or part of R.
!&gt;          See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains part of the triangular matrix R if
!&gt;          M-K-L &lt; 0.  See Purpose for details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (N)
!&gt;
!&gt;          On exit, ALPHA and BETA contain the generalized singular
!&gt;          value pairs of A and B;
!&gt;            ALPHA(1:K) = 1,
!&gt;            BETA(1:K)  = 0,
!&gt;          and if M-K-L &gt;= 0,
!&gt;            ALPHA(K+1:K+L) = C,
!&gt;            BETA(K+1:K+L)  = S,
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)=C, ALPHA(M+1:K+L)=0
!&gt;            BETA(K+1:M) =S, BETA(M+1:K+L) =1
!&gt;          and
!&gt;            ALPHA(K+L+1:N) = 0
!&gt;            BETA(K+L+1:N)  = 0
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the M-by-M unitary matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the P-by-P unitary matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the N-by-N unitary matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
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
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt;          On exit, IWORK stores the sorting information. More
!&gt;          precisely, the following loop will sort ALPHA
!&gt;             for I = K+1, min(M,K+L)
!&gt;                 swap ALPHA(I) and ALPHA(IWORK(I))
!&gt;             endfor
!&gt;          such that ALPHA(1) &gt;= ALPHA(2) &gt;= ... &gt;= ALPHA(N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, the Jacobi-type procedure failed to
!&gt;                converge.  For further details, see subroutine CTGSJA.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLA    REAL
!&gt;  TOLB    REAL
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          rank of (A**H,B**H)**H. Generally, they are set to
!&gt;                   TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;                   TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p>
<p><b>Further Details:</b></p>
<p>CGGSVD3 replaces the deprecated subroutine CGGSVD.</p> <h3>subroutine dggsvd3 (character jobu, character jobv, character jobq, integer m, integer n, integer p, integer k, integer l, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) alpha, double precision, dimension( * ) beta, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGSVD3 computes the generalized singular value decomposition (GSVD)
!&gt; of an M-by-N real matrix A and P-by-N real matrix B:
!&gt;
!&gt;       U**T*A*Q = D1*( 0 R ),    V**T*B*Q = D2*( 0 R )
!&gt;
!&gt; where U, V and Q are orthogonal matrices.
!&gt; Let K+L = the effective numerical rank of the matrix (A**T,B**T)**T,
!&gt; then R is a K+L-by-K+L nonsingular upper triangular matrix, D1 and
!&gt; D2 are M-by-(K+L) and P-by-(K+L)  matrices and of the
!&gt; following structures, respectively:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                   K  L
!&gt;        D2 =   L ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                 N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 )
!&gt;             L (  0    0   R22 )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(K+L) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(K+L) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   R is stored in A(1:K+L,N-K-L+1:N) on exit.
!&gt;
!&gt; If M-K-L &lt; 0,
!&gt;
!&gt;                   K M-K K+L-M
!&gt;        D1 =   K ( I  0    0   )
!&gt;             M-K ( 0  C    0   )
!&gt;
!&gt;                     K M-K K+L-M
!&gt;        D2 =   M-K ( 0  S    0  )
!&gt;             K+L-M ( 0  0    I  )
!&gt;               P-L ( 0  0    0  )
!&gt;
!&gt;                    N-K-L  K   M-K  K+L-M
!&gt;   ( 0 R ) =     K ( 0    R11  R12  R13  )
!&gt;               M-K ( 0     0   R22  R23  )
!&gt;             K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   (R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N), and R33 is stored
!&gt;   ( 0  R22 R23 )
!&gt;   in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The routine computes C, S, R, and optionally the orthogonal
!&gt; transformation matrices U, V and Q.
!&gt;
!&gt; In particular, if B is an N-by-N nonsingular matrix, then the GSVD of
!&gt; A and B implicitly gives the SVD of A*inv(B):
!&gt;                      A*inv(B) = U*(D1*inv(D2))*V**T.
!&gt; If ( A**T,B**T)**T  has orthonormal columns, then the GSVD of A and B is
!&gt; also equal to the CS decomposition of A and B. Furthermore, the GSVD
!&gt; can be used to derive the solution of the eigenvalue problem:
!&gt;                      A**T*A x = lambda* B**T*B x.
!&gt; In some literature, the GSVD of A and B is presented in the form
!&gt;                  U**T*A*X = ( 0 D1 ),   V**T*B*X = ( 0 D2 )
!&gt; where U and V are orthogonal and X is nonsingular, D1 and D2 are
!&gt; ``diagonal''.  The former GSVD form can be converted to the latter
!&gt; form by taking the nonsingular matrix X as
!&gt;
!&gt;                      X = Q*( I   0    )
!&gt;                            ( 0 inv(R) ).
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose.
!&gt;          K + L = effective numerical rank of (A**T,B**T)**T.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular matrix R, or part of R.
!&gt;          See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains the triangular matrix R if M-K-L &lt; 0.
!&gt;          See Purpose for details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          On exit, ALPHA and BETA contain the generalized singular
!&gt;          value pairs of A and B;
!&gt;            ALPHA(1:K) = 1,
!&gt;            BETA(1:K)  = 0,
!&gt;          and if M-K-L &gt;= 0,
!&gt;            ALPHA(K+1:K+L) = C,
!&gt;            BETA(K+1:K+L)  = S,
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)=C, ALPHA(M+1:K+L)=0
!&gt;            BETA(K+1:M) =S, BETA(M+1:K+L) =1
!&gt;          and
!&gt;            ALPHA(K+L+1:N) = 0
!&gt;            BETA(K+L+1:N)  = 0
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the M-by-M orthogonal matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the P-by-P orthogonal matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the N-by-N orthogonal matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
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
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt;          On exit, IWORK stores the sorting information. More
!&gt;          precisely, the following loop will sort ALPHA
!&gt;             for I = K+1, min(M,K+L)
!&gt;                 swap ALPHA(I) and ALPHA(IWORK(I))
!&gt;             endfor
!&gt;          such that ALPHA(1) &gt;= ALPHA(2) &gt;= ... &gt;= ALPHA(N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, the Jacobi-type procedure failed to
!&gt;                converge.  For further details, see subroutine DTGSJA.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLA    DOUBLE PRECISION
!&gt;  TOLB    DOUBLE PRECISION
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          rank of (A**T,B**T)**T. Generally, they are set to
!&gt;                   TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;                   TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p>
<p><b>Further Details:</b></p>
<p>DGGSVD3 replaces the deprecated subroutine DGGSVD.</p> <h3>subroutine sggsvd3 (character jobu, character jobv, character jobq, integer m, integer n, integer p, integer k, integer l, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) alpha, real, dimension( * ) beta, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldq, * ) q, integer ldq, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGSVD3 computes the generalized singular value decomposition (GSVD)
!&gt; of an M-by-N real matrix A and P-by-N real matrix B:
!&gt;
!&gt;       U**T*A*Q = D1*( 0 R ),    V**T*B*Q = D2*( 0 R )
!&gt;
!&gt; where U, V and Q are orthogonal matrices.
!&gt; Let K+L = the effective numerical rank of the matrix (A**T,B**T)**T,
!&gt; then R is a K+L-by-K+L nonsingular upper triangular matrix, D1 and
!&gt; D2 are M-by-(K+L) and P-by-(K+L)  matrices and of the
!&gt; following structures, respectively:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                   K  L
!&gt;        D2 =   L ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                 N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 )
!&gt;             L (  0    0   R22 )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(K+L) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(K+L) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   R is stored in A(1:K+L,N-K-L+1:N) on exit.
!&gt;
!&gt; If M-K-L &lt; 0,
!&gt;
!&gt;                   K M-K K+L-M
!&gt;        D1 =   K ( I  0    0   )
!&gt;             M-K ( 0  C    0   )
!&gt;
!&gt;                     K M-K K+L-M
!&gt;        D2 =   M-K ( 0  S    0  )
!&gt;             K+L-M ( 0  0    I  )
!&gt;               P-L ( 0  0    0  )
!&gt;
!&gt;                    N-K-L  K   M-K  K+L-M
!&gt;   ( 0 R ) =     K ( 0    R11  R12  R13  )
!&gt;               M-K ( 0     0   R22  R23  )
!&gt;             K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   (R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N), and R33 is stored
!&gt;   ( 0  R22 R23 )
!&gt;   in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The routine computes C, S, R, and optionally the orthogonal
!&gt; transformation matrices U, V and Q.
!&gt;
!&gt; In particular, if B is an N-by-N nonsingular matrix, then the GSVD of
!&gt; A and B implicitly gives the SVD of A*inv(B):
!&gt;                      A*inv(B) = U*(D1*inv(D2))*V**T.
!&gt; If ( A**T,B**T)**T  has orthonormal columns, then the GSVD of A and B is
!&gt; also equal to the CS decomposition of A and B. Furthermore, the GSVD
!&gt; can be used to derive the solution of the eigenvalue problem:
!&gt;                      A**T*A x = lambda* B**T*B x.
!&gt; In some literature, the GSVD of A and B is presented in the form
!&gt;                  U**T*A*X = ( 0 D1 ),   V**T*B*X = ( 0 D2 )
!&gt; where U and V are orthogonal and X is nonsingular, D1 and D2 are
!&gt; ``diagonal''.  The former GSVD form can be converted to the latter
!&gt; form by taking the nonsingular matrix X as
!&gt;
!&gt;                      X = Q*( I   0    )
!&gt;                            ( 0 inv(R) ).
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose.
!&gt;          K + L = effective numerical rank of (A**T,B**T)**T.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular matrix R, or part of R.
!&gt;          See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains the triangular matrix R if M-K-L &lt; 0.
!&gt;          See Purpose for details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (N)
!&gt;
!&gt;          On exit, ALPHA and BETA contain the generalized singular
!&gt;          value pairs of A and B;
!&gt;            ALPHA(1:K) = 1,
!&gt;            BETA(1:K)  = 0,
!&gt;          and if M-K-L &gt;= 0,
!&gt;            ALPHA(K+1:K+L) = C,
!&gt;            BETA(K+1:K+L)  = S,
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)=C, ALPHA(M+1:K+L)=0
!&gt;            BETA(K+1:M) =S, BETA(M+1:K+L) =1
!&gt;          and
!&gt;            ALPHA(K+L+1:N) = 0
!&gt;            BETA(K+L+1:N)  = 0
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the M-by-M orthogonal matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the P-by-P orthogonal matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the N-by-N orthogonal matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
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
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt;          On exit, IWORK stores the sorting information. More
!&gt;          precisely, the following loop will sort ALPHA
!&gt;             for I = K+1, min(M,K+L)
!&gt;                 swap ALPHA(I) and ALPHA(IWORK(I))
!&gt;             endfor
!&gt;          such that ALPHA(1) &gt;= ALPHA(2) &gt;= ... &gt;= ALPHA(N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, the Jacobi-type procedure failed to
!&gt;                converge.  For further details, see subroutine STGSJA.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLA    REAL
!&gt;  TOLB    REAL
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          rank of (A**T,B**T)**T. Generally, they are set to
!&gt;                   TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;                   TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p>
<p><b>Further Details:</b></p>
<p>SGGSVD3 replaces the deprecated subroutine SGGSVD.</p> <h3>subroutine zggsvd3 (character jobu, character jobv, character jobq, integer m, integer n, integer p, integer k, integer l, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) alpha, double precision, dimension( * ) beta, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> ZGGSVD3 computes the singular value decomposition (SVD) for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGSVD3 computes the generalized singular value decomposition (GSVD)
!&gt; of an M-by-N complex matrix A and P-by-N complex matrix B:
!&gt;
!&gt;       U**H*A*Q = D1*( 0 R ),    V**H*B*Q = D2*( 0 R )
!&gt;
!&gt; where U, V and Q are unitary matrices.
!&gt; Let K+L = the effective numerical rank of the
!&gt; matrix (A**H,B**H)**H, then R is a (K+L)-by-(K+L) nonsingular upper
!&gt; triangular matrix, D1 and D2 are M-by-(K+L) and P-by-(K+L) 
!&gt; matrices and of the following structures, respectively:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                   K  L
!&gt;        D2 =   L ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                 N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 )
!&gt;             L (  0    0   R22 )
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(K+L) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(K+L) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   R is stored in A(1:K+L,N-K-L+1:N) on exit.
!&gt;
!&gt; If M-K-L &lt; 0,
!&gt;
!&gt;                   K M-K K+L-M
!&gt;        D1 =   K ( I  0    0   )
!&gt;             M-K ( 0  C    0   )
!&gt;
!&gt;                     K M-K K+L-M
!&gt;        D2 =   M-K ( 0  S    0  )
!&gt;             K+L-M ( 0  0    I  )
!&gt;               P-L ( 0  0    0  )
!&gt;
!&gt;                    N-K-L  K   M-K  K+L-M
!&gt;   ( 0 R ) =     K ( 0    R11  R12  R13  )
!&gt;               M-K ( 0     0   R22  R23  )
!&gt;             K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt;
!&gt;   C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt;   S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt;   C**2 + S**2 = I.
!&gt;
!&gt;   (R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N), and R33 is stored
!&gt;   ( 0  R22 R23 )
!&gt;   in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The routine computes C, S, R, and optionally the unitary
!&gt; transformation matrices U, V and Q.
!&gt;
!&gt; In particular, if B is an N-by-N nonsingular matrix, then the GSVD of
!&gt; A and B implicitly gives the SVD of A*inv(B):
!&gt;                      A*inv(B) = U*(D1*inv(D2))*V**H.
!&gt; If ( A**H,B**H)**H has orthonormal columns, then the GSVD of A and B is also
!&gt; equal to the CS decomposition of A and B. Furthermore, the GSVD can
!&gt; be used to derive the solution of the eigenvalue problem:
!&gt;                      A**H*A x = lambda* B**H*B x.
!&gt; In some literature, the GSVD of A and B is presented in the form
!&gt;                  U**H*A*X = ( 0 D1 ),   V**H*B*X = ( 0 D2 )
!&gt; where U and V are orthogonal and X is nonsingular, and D1 and D2 are
!&gt; ``diagonal''.  The former GSVD form can be converted to the latter
!&gt; form by taking the nonsingular matrix X as
!&gt;
!&gt;                       X = Q*(  I   0    )
!&gt;                             (  0 inv(R) )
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows of the matrix B.  P &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          On exit, K and L specify the dimension of the subblocks
!&gt;          described in Purpose.
!&gt;          K + L = effective numerical rank of (A**H,B**H)**H.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A contains the triangular matrix R, or part of R.
!&gt;          See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, B contains part of the triangular matrix R if
!&gt;          M-K-L &lt; 0.  See Purpose for details.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,P).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          On exit, ALPHA and BETA contain the generalized singular
!&gt;          value pairs of A and B;
!&gt;            ALPHA(1:K) = 1,
!&gt;            BETA(1:K)  = 0,
!&gt;          and if M-K-L &gt;= 0,
!&gt;            ALPHA(K+1:K+L) = C,
!&gt;            BETA(K+1:K+L)  = S,
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)=C, ALPHA(M+1:K+L)=0
!&gt;            BETA(K+1:M) =S, BETA(M+1:K+L) =1
!&gt;          and
!&gt;            ALPHA(K+L+1:N) = 0
!&gt;            BETA(K+L+1:N)  = 0
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU,M)
!&gt;          If JOBU = 'U', U contains the M-by-M unitary matrix U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,P)
!&gt;          If JOBV = 'V', V contains the P-by-P unitary matrix V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          If JOBQ = 'Q', Q contains the N-by-N unitary matrix Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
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
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt;          On exit, IWORK stores the sorting information. More
!&gt;          precisely, the following loop will sort ALPHA
!&gt;             for I = K+1, min(M,K+L)
!&gt;                 swap ALPHA(I) and ALPHA(IWORK(I))
!&gt;             endfor
!&gt;          such that ALPHA(1) &gt;= ALPHA(2) &gt;= ... &gt;= ALPHA(N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, the Jacobi-type procedure failed to
!&gt;                converge.  For further details, see subroutine ZTGSJA.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLA    DOUBLE PRECISION
!&gt;  TOLB    DOUBLE PRECISION
!&gt;          TOLA and TOLB are the thresholds to determine the effective
!&gt;          rank of (A**H,B**H)**H. Generally, they are set to
!&gt;                   TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;                   TOLB = MAX(P,N)*norm(B)*MACHEPS.
!&gt;          The size of TOLA and TOLB may affect the size of backward
!&gt;          errors of the decomposition.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p>
<p><b>Further Details:</b></p>
<p>ZGGSVD3 replaces the deprecated subroutine ZGGSVD.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
