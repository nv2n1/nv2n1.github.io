---
title: "tgsja(3)"
name: "tgsja"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgsja/"
description: "tgsja – tgsja: generalized SVD of trapezoidal matrices, step in ggsvd3"
---

<p>tgsja – tgsja: generalized SVD of trapezoidal matrices, step in ggsvd3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgsja (jobu, jobv, jobq, m, p, n, k, l, a, lda, b, ldb, tola, tolb, alpha, beta, u, ldu, v, ldv, q, ldq, work, ncycle, info) CTGSJA subroutine dtgsja (jobu, jobv, jobq, m, p, n, k, l, a, lda, b, ldb, tola, tolb, alpha, beta, u, ldu, v, ldv, q, ldq, work, ncycle, info) DTGSJA subroutine stgsja (jobu, jobv, jobq, m, p, n, k, l, a, lda, b, ldb, tola, tolb, alpha, beta, u, ldu, v, ldv, q, ldq, work, ncycle, info) STGSJA subroutine ztgsja (jobu, jobv, jobq, m, p, n, k, l, a, lda, b, ldb, tola, tolb, alpha, beta, u, ldu, v, ldv, q, ldq, work, ncycle, info) ZTGSJA</p> <h2>Function Documentation</h2> <h3>subroutine ctgsja (character jobu, character jobv, character jobq, integer m, integer p, integer n, integer k, integer l, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, real tola, real tolb, real, dimension( * ) alpha, real, dimension( * ) beta, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( * ) work, integer ncycle, integer info)</h3>
<p><b>CTGSJA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGSJA computes the generalized singular value decomposition (GSVD)
!&gt; of two complex upper triangular (or trapezoidal) matrices A and B.
!&gt;
!&gt; On entry, it is assumed that matrices A and B have the following
!&gt; forms, which may be obtained by the preprocessing subroutine CGGSVP
!&gt; from a general M-by-N matrix A and P-by-N matrix B:
!&gt;
!&gt;              N-K-L  K    L
!&gt;    A =    K ( 0    A12  A13 ) if M-K-L &gt;= 0;
!&gt;           L ( 0     0   A23 )
!&gt;       M-K-L ( 0     0    0  )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    A =  K ( 0    A12  A13 ) if M-K-L &lt; 0;
!&gt;       M-K ( 0     0   A23 )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    B =  L ( 0     0   B13 )
!&gt;       P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.
!&gt;
!&gt; On exit,
!&gt;
!&gt;        U**H *A*Q = D1*( 0 R ),    V**H *B*Q = D2*( 0 R ),
!&gt;
!&gt; where U, V and Q are unitary matrices.
!&gt; R is a nonsingular upper triangular matrix, and D1
!&gt; and D2 are ``diagonal'' matrices, which are of the following
!&gt; structures:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                    K  L
!&gt;        D2 = L   ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 ) K
!&gt;             L (  0    0   R22 ) L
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
!&gt;                K M-K K+L-M
!&gt;     D1 =   K ( I  0    0   )
!&gt;          M-K ( 0  C    0   )
!&gt;
!&gt;                  K M-K K+L-M
!&gt;     D2 =   M-K ( 0  S    0   )
!&gt;          K+L-M ( 0  0    I   )
!&gt;            P-L ( 0  0    0   )
!&gt;
!&gt;                N-K-L  K   M-K  K+L-M
!&gt; ( 0 R ) =    K ( 0    R11  R12  R13  )
!&gt;           M-K ( 0     0   R22  R23  )
!&gt;         K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt; C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt; S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt; C**2 + S**2 = I.
!&gt;
!&gt; R = ( R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N) and R33 is stored
!&gt;     (  0  R22 R23 )
!&gt; in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The computation of the unitary transformation matrices U, V or Q
!&gt; is optional.  These matrices may either be formed explicitly, or they
!&gt; may be postmultiplied into input matrices U1, V1, or Q1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  U must contain a unitary matrix U1 on entry, and
!&gt;                  the product U1*U is returned;
!&gt;          = 'I':  U is initialized to the unit matrix, and the
!&gt;                  unitary matrix U is returned;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  V must contain a unitary matrix V1 on entry, and
!&gt;                  the product V1*V is returned;
!&gt;          = 'I':  V is initialized to the unit matrix, and the
!&gt;                  unitary matrix V is returned;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Q must contain a unitary matrix Q1 on entry, and
!&gt;                  the product Q1*Q is returned;
!&gt;          = 'I':  Q is initialized to the unit matrix, and the
!&gt;                  unitary matrix Q is returned;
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
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          K and L specify the subblocks in the input matrices A and B:
!&gt;          A23 = A(K+1:MIN(K+L,M),N-L+1:N) and B13 = B(1:L,,N-L+1:N)
!&gt;          of A and B, whose GSVD is going to be computed by CTGSJA.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A(N-K+1:N,1:MIN(K+L,M) ) contains the triangular
!&gt;          matrix R or part of R.  See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, if necessary, B(M-K+1:L,N+M-K-L+1:N) contains
!&gt;          a part of R.  See Purpose for details.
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
!&gt;          TOLA and TOLB are the convergence criteria for the Jacobi-
!&gt;          Kogbetliantz iteration procedure. Generally, they are the
!&gt;          same as used in the preprocessing step, say
!&gt;              TOLA = MAX(M,N)*norm(A)*MACHEPS,
!&gt;              TOLB = MAX(P,N)*norm(B)*MACHEPS.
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
!&gt;            ALPHA(K+1:K+L) = diag(C),
!&gt;            BETA(K+1:K+L)  = diag(S),
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)= C, ALPHA(M+1:K+L)= 0
!&gt;            BETA(K+1:M) = S, BETA(M+1:K+L) = 1.
!&gt;          Furthermore, if K+L &lt; N,
!&gt;            ALPHA(K+L+1:N) = 0
!&gt;            BETA(K+L+1:N)  = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU,M)
!&gt;          On entry, if JOBU = 'U', U must contain a matrix U1 (usually
!&gt;          the unitary matrix returned by CGGSVP).
!&gt;          On exit,
!&gt;          if JOBU = 'I', U contains the unitary matrix U;
!&gt;          if JOBU = 'U', U contains the product U1*U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,P)
!&gt;          On entry, if JOBV = 'V', V must contain a matrix V1 (usually
!&gt;          the unitary matrix returned by CGGSVP).
!&gt;          On exit,
!&gt;          if JOBV = 'I', V contains the unitary matrix V;
!&gt;          if JOBV = 'V', V contains the product V1*V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          On entry, if JOBQ = 'Q', Q must contain a matrix Q1 (usually
!&gt;          the unitary matrix returned by CGGSVP).
!&gt;          On exit,
!&gt;          if JOBQ = 'I', Q contains the unitary matrix Q;
!&gt;          if JOBQ = 'Q', Q contains the product Q1*Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>NCYCLE</i></p>

<pre>!&gt;          NCYCLE is INTEGER
!&gt;          The number of cycles required for convergence.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the procedure does not converge after MAXIT cycles.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  MAXIT   INTEGER
!&gt;          MAXIT specifies the total loops that the iterative procedure
!&gt;          may take. If after MAXIT cycles, the routine fails to
!&gt;          converge, we return INFO = 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  CTGSJA essentially uses a variant of Kogbetliantz algorithm to reduce
!&gt;  min(L,M-K)-by-L triangular (or trapezoidal) matrix A23 and L-by-L
!&gt;  matrix B13 to the form:
!&gt;
!&gt;           U1**H *A13*Q1 = C1*R1; V1**H *B13*Q1 = S1*R1,
!&gt;
!&gt;  where U1, V1 and Q1 are unitary matrix.
!&gt;  C1 and S1 are diagonal matrices satisfying
!&gt;
!&gt;                C1**2 + S1**2 = I,
!&gt;
!&gt;  and R1 is an L-by-L nonsingular upper triangular matrix.
!&gt; </pre> <h3>subroutine dtgsja (character jobu, character jobv, character jobq, integer m, integer p, integer n, integer k, integer l, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision tola, double precision tolb, double precision, dimension( * ) alpha, double precision, dimension( * ) beta, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) work, integer ncycle, integer info)</h3>
<p><b>DTGSJA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGSJA computes the generalized singular value decomposition (GSVD)
!&gt; of two real upper triangular (or trapezoidal) matrices A and B.
!&gt;
!&gt; On entry, it is assumed that matrices A and B have the following
!&gt; forms, which may be obtained by the preprocessing subroutine DGGSVP
!&gt; from a general M-by-N matrix A and P-by-N matrix B:
!&gt;
!&gt;              N-K-L  K    L
!&gt;    A =    K ( 0    A12  A13 ) if M-K-L &gt;= 0;
!&gt;           L ( 0     0   A23 )
!&gt;       M-K-L ( 0     0    0  )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    A =  K ( 0    A12  A13 ) if M-K-L &lt; 0;
!&gt;       M-K ( 0     0   A23 )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    B =  L ( 0     0   B13 )
!&gt;       P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.
!&gt;
!&gt; On exit,
!&gt;
!&gt;        U**T *A*Q = D1*( 0 R ),    V**T *B*Q = D2*( 0 R ),
!&gt;
!&gt; where U, V and Q are orthogonal matrices.
!&gt; R is a nonsingular upper triangular matrix, and D1 and D2 are
!&gt; ``diagonal'' matrices, which are of the following structures:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                   K  L
!&gt;        D2 = L   ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 ) K
!&gt;             L (  0    0   R22 ) L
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
!&gt;                K M-K K+L-M
!&gt;     D1 =   K ( I  0    0   )
!&gt;          M-K ( 0  C    0   )
!&gt;
!&gt;                  K M-K K+L-M
!&gt;     D2 =   M-K ( 0  S    0   )
!&gt;          K+L-M ( 0  0    I   )
!&gt;            P-L ( 0  0    0   )
!&gt;
!&gt;                N-K-L  K   M-K  K+L-M
!&gt; ( 0 R ) =    K ( 0    R11  R12  R13  )
!&gt;           M-K ( 0     0   R22  R23  )
!&gt;         K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt; C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt; S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt; C**2 + S**2 = I.
!&gt;
!&gt; R = ( R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N) and R33 is stored
!&gt;     (  0  R22 R23 )
!&gt; in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The computation of the orthogonal transformation matrices U, V or Q
!&gt; is optional.  These matrices may either be formed explicitly, or they
!&gt; may be postmultiplied into input matrices U1, V1, or Q1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  U must contain an orthogonal matrix U1 on entry, and
!&gt;                  the product U1*U is returned;
!&gt;          = 'I':  U is initialized to the unit matrix, and the
!&gt;                  orthogonal matrix U is returned;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  V must contain an orthogonal matrix V1 on entry, and
!&gt;                  the product V1*V is returned;
!&gt;          = 'I':  V is initialized to the unit matrix, and the
!&gt;                  orthogonal matrix V is returned;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Q must contain an orthogonal matrix Q1 on entry, and
!&gt;                  the product Q1*Q is returned;
!&gt;          = 'I':  Q is initialized to the unit matrix, and the
!&gt;                  orthogonal matrix Q is returned;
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
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          K and L specify the subblocks in the input matrices A and B:
!&gt;          A23 = A(K+1:MIN(K+L,M),N-L+1:N) and B13 = B(1:L,N-L+1:N)
!&gt;          of A and B, whose GSVD is going to be computed by DTGSJA.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A(N-K+1:N,1:MIN(K+L,M) ) contains the triangular
!&gt;          matrix R or part of R.  See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, if necessary, B(M-K+1:L,N+M-K-L+1:N) contains
!&gt;          a part of R.  See Purpose for details.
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
!&gt;          TOLA and TOLB are the convergence criteria for the Jacobi-
!&gt;          Kogbetliantz iteration procedure. Generally, they are the
!&gt;          same as used in the preprocessing step, say
!&gt;              TOLA = max(M,N)*norm(A)*MAZHEPS,
!&gt;              TOLB = max(P,N)*norm(B)*MAZHEPS.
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
!&gt;            ALPHA(K+1:K+L) = diag(C),
!&gt;            BETA(K+1:K+L)  = diag(S),
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)= C, ALPHA(M+1:K+L)= 0
!&gt;            BETA(K+1:M) = S, BETA(M+1:K+L) = 1.
!&gt;          Furthermore, if K+L &lt; N,
!&gt;            ALPHA(K+L+1:N) = 0 and
!&gt;            BETA(K+L+1:N)  = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,M)
!&gt;          On entry, if JOBU = 'U', U must contain a matrix U1 (usually
!&gt;          the orthogonal matrix returned by DGGSVP).
!&gt;          On exit,
!&gt;          if JOBU = 'I', U contains the orthogonal matrix U;
!&gt;          if JOBU = 'U', U contains the product U1*U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,P)
!&gt;          On entry, if JOBV = 'V', V must contain a matrix V1 (usually
!&gt;          the orthogonal matrix returned by DGGSVP).
!&gt;          On exit,
!&gt;          if JOBV = 'I', V contains the orthogonal matrix V;
!&gt;          if JOBV = 'V', V contains the product V1*V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if JOBQ = 'Q', Q must contain a matrix Q1 (usually
!&gt;          the orthogonal matrix returned by DGGSVP).
!&gt;          On exit,
!&gt;          if JOBQ = 'I', Q contains the orthogonal matrix Q;
!&gt;          if JOBQ = 'Q', Q contains the product Q1*Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>NCYCLE</i></p>

<pre>!&gt;          NCYCLE is INTEGER
!&gt;          The number of cycles required for convergence.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the procedure does not converge after MAXIT cycles.
!&gt; </pre> 
<pre>!&gt;  Internal Parameters
!&gt;  ===================
!&gt;
!&gt;  MAXIT   INTEGER
!&gt;          MAXIT specifies the total loops that the iterative procedure
!&gt;          may take. If after MAXIT cycles, the routine fails to
!&gt;          converge, we return INFO = 1.
!&gt; .fi</pre>

<pre><b>Author</b></pre> <pre>Univ. of Tennessee 
</pre>
<pre>Univ. of California Berkeley 
</pre>
<pre>Univ. of Colorado Denver 
</pre>
<pre>NAG Ltd. </pre> <pre><b>Further Details:</b></pre> 
<pre>!&gt;
!&gt;  DTGSJA essentially uses a variant of Kogbetliantz algorithm to reduce
!&gt;  min(L,M-K)-by-L triangular (or trapezoidal) matrix A23 and L-by-L
!&gt;  matrix B13 to the form:
!&gt;
!&gt;           U1**T *A13*Q1 = C1*R1; V1**T *B13*Q1 = S1*R1,
!&gt;
!&gt;  where U1, V1 and Q1 are orthogonal matrix, and Z**T is the transpose
!&gt;  of Z.  C1 and S1 are diagonal matrices satisfying
!&gt;
!&gt;                C1**2 + S1**2 = I,
!&gt;
!&gt;  and R1 is an L-by-L nonsingular upper triangular matrix.
!&gt; </pre> <h3>subroutine stgsja (character jobu, character jobv, character jobq, integer m, integer p, integer n, integer k, integer l, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real tola, real tolb, real, dimension( * ) alpha, real, dimension( * ) beta, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldq, * ) q, integer ldq, real, dimension( * ) work, integer ncycle, integer info)</h3>
<p><b>STGSJA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGSJA computes the generalized singular value decomposition (GSVD)
!&gt; of two real upper triangular (or trapezoidal) matrices A and B.
!&gt;
!&gt; On entry, it is assumed that matrices A and B have the following
!&gt; forms, which may be obtained by the preprocessing subroutine SGGSVP
!&gt; from a general M-by-N matrix A and P-by-N matrix B:
!&gt;
!&gt;              N-K-L  K    L
!&gt;    A =    K ( 0    A12  A13 ) if M-K-L &gt;= 0;
!&gt;           L ( 0     0   A23 )
!&gt;       M-K-L ( 0     0    0  )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    A =  K ( 0    A12  A13 ) if M-K-L &lt; 0;
!&gt;       M-K ( 0     0   A23 )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    B =  L ( 0     0   B13 )
!&gt;       P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.
!&gt;
!&gt; On exit,
!&gt;
!&gt;        U**T *A*Q = D1*( 0 R ),    V**T *B*Q = D2*( 0 R ),
!&gt;
!&gt; where U, V and Q are orthogonal matrices.
!&gt; R is a nonsingular upper triangular matrix, and D1 and D2 are
!&gt; ``diagonal'' matrices, which are of the following structures:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                   K  L
!&gt;        D2 = L   ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 ) K
!&gt;             L (  0    0   R22 ) L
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
!&gt;                K M-K K+L-M
!&gt;     D1 =   K ( I  0    0   )
!&gt;          M-K ( 0  C    0   )
!&gt;
!&gt;                  K M-K K+L-M
!&gt;     D2 =   M-K ( 0  S    0   )
!&gt;          K+L-M ( 0  0    I   )
!&gt;            P-L ( 0  0    0   )
!&gt;
!&gt;                N-K-L  K   M-K  K+L-M
!&gt; ( 0 R ) =    K ( 0    R11  R12  R13  )
!&gt;           M-K ( 0     0   R22  R23  )
!&gt;         K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt; C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt; S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt; C**2 + S**2 = I.
!&gt;
!&gt; R = ( R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N) and R33 is stored
!&gt;     (  0  R22 R23 )
!&gt; in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The computation of the orthogonal transformation matrices U, V or Q
!&gt; is optional.  These matrices may either be formed explicitly, or they
!&gt; may be postmultiplied into input matrices U1, V1, or Q1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  U must contain an orthogonal matrix U1 on entry, and
!&gt;                  the product U1*U is returned;
!&gt;          = 'I':  U is initialized to the unit matrix, and the
!&gt;                  orthogonal matrix U is returned;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  V must contain an orthogonal matrix V1 on entry, and
!&gt;                  the product V1*V is returned;
!&gt;          = 'I':  V is initialized to the unit matrix, and the
!&gt;                  orthogonal matrix V is returned;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Q must contain an orthogonal matrix Q1 on entry, and
!&gt;                  the product Q1*Q is returned;
!&gt;          = 'I':  Q is initialized to the unit matrix, and the
!&gt;                  orthogonal matrix Q is returned;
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
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          K and L specify the subblocks in the input matrices A and B:
!&gt;          A23 = A(K+1:MIN(K+L,M),N-L+1:N) and B13 = B(1:L,N-L+1:N)
!&gt;          of A and B, whose GSVD is going to be computed by STGSJA.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A(N-K+1:N,1:MIN(K+L,M) ) contains the triangular
!&gt;          matrix R or part of R.  See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, if necessary, B(M-K+1:L,N+M-K-L+1:N) contains
!&gt;          a part of R.  See Purpose for details.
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
!&gt;          TOLA and TOLB are the convergence criteria for the Jacobi-
!&gt;          Kogbetliantz iteration procedure. Generally, they are the
!&gt;          same as used in the preprocessing step, say
!&gt;              TOLA = max(M,N)*norm(A)*MACHEPS,
!&gt;              TOLB = max(P,N)*norm(B)*MACHEPS.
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
!&gt;            ALPHA(K+1:K+L) = diag(C),
!&gt;            BETA(K+1:K+L)  = diag(S),
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)= C, ALPHA(M+1:K+L)= 0
!&gt;            BETA(K+1:M) = S, BETA(M+1:K+L) = 1.
!&gt;          Furthermore, if K+L &lt; N,
!&gt;            ALPHA(K+L+1:N) = 0 and
!&gt;            BETA(K+L+1:N)  = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,M)
!&gt;          On entry, if JOBU = 'U', U must contain a matrix U1 (usually
!&gt;          the orthogonal matrix returned by SGGSVP).
!&gt;          On exit,
!&gt;          if JOBU = 'I', U contains the orthogonal matrix U;
!&gt;          if JOBU = 'U', U contains the product U1*U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,P)
!&gt;          On entry, if JOBV = 'V', V must contain a matrix V1 (usually
!&gt;          the orthogonal matrix returned by SGGSVP).
!&gt;          On exit,
!&gt;          if JOBV = 'I', V contains the orthogonal matrix V;
!&gt;          if JOBV = 'V', V contains the product V1*V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if JOBQ = 'Q', Q must contain a matrix Q1 (usually
!&gt;          the orthogonal matrix returned by SGGSVP).
!&gt;          On exit,
!&gt;          if JOBQ = 'I', Q contains the orthogonal matrix Q;
!&gt;          if JOBQ = 'Q', Q contains the product Q1*Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>NCYCLE</i></p>

<pre>!&gt;          NCYCLE is INTEGER
!&gt;          The number of cycles required for convergence.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the procedure does not converge after MAXIT cycles.
!&gt; </pre> 
<pre>!&gt;  Internal Parameters
!&gt;  ===================
!&gt;
!&gt;  MAXIT   INTEGER
!&gt;          MAXIT specifies the total loops that the iterative procedure
!&gt;          may take. If after MAXIT cycles, the routine fails to
!&gt;          converge, we return INFO = 1.
!&gt; .fi</pre>

<pre><b>Author</b></pre> <pre>Univ. of Tennessee 
</pre>
<pre>Univ. of California Berkeley 
</pre>
<pre>Univ. of Colorado Denver 
</pre>
<pre>NAG Ltd. </pre> <pre><b>Further Details:</b></pre> 
<pre>!&gt;
!&gt;  STGSJA essentially uses a variant of Kogbetliantz algorithm to reduce
!&gt;  min(L,M-K)-by-L triangular (or trapezoidal) matrix A23 and L-by-L
!&gt;  matrix B13 to the form:
!&gt;
!&gt;           U1**T *A13*Q1 = C1*R1; V1**T *B13*Q1 = S1*R1,
!&gt;
!&gt;  where U1, V1 and Q1 are orthogonal matrix, and Z**T is the transpose
!&gt;  of Z.  C1 and S1 are diagonal matrices satisfying
!&gt;
!&gt;                C1**2 + S1**2 = I,
!&gt;
!&gt;  and R1 is an L-by-L nonsingular upper triangular matrix.
!&gt; </pre> <h3>subroutine ztgsja (character jobu, character jobv, character jobq, integer m, integer p, integer n, integer k, integer l, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, double precision tola, double precision tolb, double precision, dimension( * ) alpha, double precision, dimension( * ) beta, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( * ) work, integer ncycle, integer info)</h3>
<p><b>ZTGSJA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGSJA computes the generalized singular value decomposition (GSVD)
!&gt; of two complex upper triangular (or trapezoidal) matrices A and B.
!&gt;
!&gt; On entry, it is assumed that matrices A and B have the following
!&gt; forms, which may be obtained by the preprocessing subroutine ZGGSVP
!&gt; from a general M-by-N matrix A and P-by-N matrix B:
!&gt;
!&gt;              N-K-L  K    L
!&gt;    A =    K ( 0    A12  A13 ) if M-K-L &gt;= 0;
!&gt;           L ( 0     0   A23 )
!&gt;       M-K-L ( 0     0    0  )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    A =  K ( 0    A12  A13 ) if M-K-L &lt; 0;
!&gt;       M-K ( 0     0   A23 )
!&gt;
!&gt;            N-K-L  K    L
!&gt;    B =  L ( 0     0   B13 )
!&gt;       P-L ( 0     0    0  )
!&gt;
!&gt; where the K-by-K matrix A12 and L-by-L matrix B13 are nonsingular
!&gt; upper triangular; A23 is L-by-L upper triangular if M-K-L &gt;= 0,
!&gt; otherwise A23 is (M-K)-by-L upper trapezoidal.
!&gt;
!&gt; On exit,
!&gt;
!&gt;        U**H *A*Q = D1*( 0 R ),    V**H *B*Q = D2*( 0 R ),
!&gt;
!&gt; where U, V and Q are unitary matrices.
!&gt; R is a nonsingular upper triangular matrix, and D1
!&gt; and D2 are ``diagonal'' matrices, which are of the following
!&gt; structures:
!&gt;
!&gt; If M-K-L &gt;= 0,
!&gt;
!&gt;                     K  L
!&gt;        D1 =     K ( I  0 )
!&gt;                 L ( 0  C )
!&gt;             M-K-L ( 0  0 )
!&gt;
!&gt;                    K  L
!&gt;        D2 = L   ( 0  S )
!&gt;             P-L ( 0  0 )
!&gt;
!&gt;                N-K-L  K    L
!&gt;   ( 0 R ) = K (  0   R11  R12 ) K
!&gt;             L (  0    0   R22 ) L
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
!&gt;                K M-K K+L-M
!&gt;     D1 =   K ( I  0    0   )
!&gt;          M-K ( 0  C    0   )
!&gt;
!&gt;                  K M-K K+L-M
!&gt;     D2 =   M-K ( 0  S    0   )
!&gt;          K+L-M ( 0  0    I   )
!&gt;            P-L ( 0  0    0   )
!&gt;
!&gt;                N-K-L  K   M-K  K+L-M
!&gt; ( 0 R ) =    K ( 0    R11  R12  R13  )
!&gt;           M-K ( 0     0   R22  R23  )
!&gt;         K+L-M ( 0     0    0   R33  )
!&gt;
!&gt; where
!&gt; C = diag( ALPHA(K+1), ... , ALPHA(M) ),
!&gt; S = diag( BETA(K+1),  ... , BETA(M) ),
!&gt; C**2 + S**2 = I.
!&gt;
!&gt; R = ( R11 R12 R13 ) is stored in A(1:M, N-K-L+1:N) and R33 is stored
!&gt;     (  0  R22 R23 )
!&gt; in B(M-K+1:L,N+M-K-L+1:N) on exit.
!&gt;
!&gt; The computation of the unitary transformation matrices U, V or Q
!&gt; is optional.  These matrices may either be formed explicitly, or they
!&gt; may be postmultiplied into input matrices U1, V1, or Q1.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          = 'U':  U must contain a unitary matrix U1 on entry, and
!&gt;                  the product U1*U is returned;
!&gt;          = 'I':  U is initialized to the unit matrix, and the
!&gt;                  unitary matrix U is returned;
!&gt;          = 'N':  U is not computed.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          = 'V':  V must contain a unitary matrix V1 on entry, and
!&gt;                  the product V1*V is returned;
!&gt;          = 'I':  V is initialized to the unit matrix, and the
!&gt;                  unitary matrix V is returned;
!&gt;          = 'N':  V is not computed.
!&gt; </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;          JOBQ is CHARACTER*1
!&gt;          = 'Q':  Q must contain a unitary matrix Q1 on entry, and
!&gt;                  the product Q1*Q is returned;
!&gt;          = 'I':  Q is initialized to the unit matrix, and the
!&gt;                  unitary matrix Q is returned;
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
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;
!&gt;          K and L specify the subblocks in the input matrices A and B:
!&gt;          A23 = A(K+1:MIN(K+L,M),N-L+1:N) and B13 = B(1:L,,N-L+1:N)
!&gt;          of A and B, whose GSVD is going to be computed by ZTGSJA.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, A(N-K+1:N,1:MIN(K+L,M) ) contains the triangular
!&gt;          matrix R or part of R.  See Purpose for details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the P-by-N matrix B.
!&gt;          On exit, if necessary, B(M-K+1:L,N+M-K-L+1:N) contains
!&gt;          a part of R.  See Purpose for details.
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
!&gt;          TOLA and TOLB are the convergence criteria for the Jacobi-
!&gt;          Kogbetliantz iteration procedure. Generally, they are the
!&gt;          same as used in the preprocessing step, say
!&gt;              TOLA = MAX(M,N)*norm(A)*MAZHEPS,
!&gt;              TOLB = MAX(P,N)*norm(B)*MAZHEPS.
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
!&gt;            ALPHA(K+1:K+L) = diag(C),
!&gt;            BETA(K+1:K+L)  = diag(S),
!&gt;          or if M-K-L &lt; 0,
!&gt;            ALPHA(K+1:M)= C, ALPHA(M+1:K+L)= 0
!&gt;            BETA(K+1:M) = S, BETA(M+1:K+L) = 1.
!&gt;          Furthermore, if K+L &lt; N,
!&gt;            ALPHA(K+L+1:N) = 0 and
!&gt;            BETA(K+L+1:N)  = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU,M)
!&gt;          On entry, if JOBU = 'U', U must contain a matrix U1 (usually
!&gt;          the unitary matrix returned by ZGGSVP).
!&gt;          On exit,
!&gt;          if JOBU = 'I', U contains the unitary matrix U;
!&gt;          if JOBU = 'U', U contains the product U1*U.
!&gt;          If JOBU = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U. LDU &gt;= max(1,M) if
!&gt;          JOBU = 'U'; LDU &gt;= 1 otherwise.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,P)
!&gt;          On entry, if JOBV = 'V', V must contain a matrix V1 (usually
!&gt;          the unitary matrix returned by ZGGSVP).
!&gt;          On exit,
!&gt;          if JOBV = 'I', V contains the unitary matrix V;
!&gt;          if JOBV = 'V', V contains the product V1*V.
!&gt;          If JOBV = 'N', V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,P) if
!&gt;          JOBV = 'V'; LDV &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          On entry, if JOBQ = 'Q', Q must contain a matrix Q1 (usually
!&gt;          the unitary matrix returned by ZGGSVP).
!&gt;          On exit,
!&gt;          if JOBQ = 'I', Q contains the unitary matrix Q;
!&gt;          if JOBQ = 'Q', Q contains the product Q1*Q.
!&gt;          If JOBQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q. LDQ &gt;= max(1,N) if
!&gt;          JOBQ = 'Q'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>NCYCLE</i></p>

<pre>!&gt;          NCYCLE is INTEGER
!&gt;          The number of cycles required for convergence.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1:  the procedure does not converge after MAXIT cycles.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  MAXIT   INTEGER
!&gt;          MAXIT specifies the total loops that the iterative procedure
!&gt;          may take. If after MAXIT cycles, the routine fails to
!&gt;          converge, we return INFO = 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  ZTGSJA essentially uses a variant of Kogbetliantz algorithm to reduce
!&gt;  min(L,M-K)-by-L triangular (or trapezoidal) matrix A23 and L-by-L
!&gt;  matrix B13 to the form:
!&gt;
!&gt;           U1**H *A13*Q1 = C1*R1; V1**H *B13*Q1 = S1*R1,
!&gt;
!&gt;  where U1, V1 and Q1 are unitary matrix.
!&gt;  C1 and S1 are diagonal matrices satisfying
!&gt;
!&gt;                C1**2 + S1**2 = I,
!&gt;
!&gt;  and R1 is an L-by-L nonsingular upper triangular matrix.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
