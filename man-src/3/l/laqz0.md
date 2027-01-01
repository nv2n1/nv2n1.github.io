---
title: "laqz0(3)"
name: "laqz0"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqz0/"
description: "laqz0 – laqz0: step in ggev3, gges3"
---

<p>laqz0 – laqz0: step in ggev3, gges3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine claqz0 (wants, wantq, wantz, n, ilo, ihi, a, lda, b, ldb, alpha, beta, q, ldq, z, ldz, work, lwork, rwork, rec, info) CLAQZ0 recursive subroutine dlaqz0 (wants, wantq, wantz, n, ilo, ihi, a, lda, b, ldb, alphar, alphai, beta, q, ldq, z, ldz, work, lwork, rec, info) DLAQZ0 recursive subroutine slaqz0 (wants, wantq, wantz, n, ilo, ihi, a, lda, b, ldb, alphar, alphai, beta, q, ldq, z, ldz, work, lwork, rec, info) SLAQZ0 recursive subroutine zlaqz0 (wants, wantq, wantz, n, ilo, ihi, a, lda, b, ldb, alpha, beta, q, ldq, z, ldz, work, lwork, rwork, rec, info) ZLAQZ0</p> <h2>Function Documentation</h2> <h3>recursive subroutine claqz0 (character, intent(in) wants, character, intent(in) wantq, character, intent(in) wantz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, complex, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, complex, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, complex, dimension( * ), intent(inout) alpha, complex, dimension( * ), intent(inout) beta, complex, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, complex, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, complex, dimension( * ), intent(inout) work, integer, intent(in) lwork, real, dimension( * ), intent(out) rwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>CLAQZ0</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQZ0 computes the eigenvalues of a matrix pair (H,T),
!&gt; where H is an upper Hessenberg matrix and T is upper triangular,
!&gt; using the double-shift QZ method.
!&gt; Matrix pairs of this type are produced by the reduction to
!&gt; generalized upper Hessenberg form of a matrix pair (A,B):
!&gt;
!&gt;    A = Q1*H*Z1**H,  B = Q1*T*Z1**H,
!&gt;
!&gt; as computed by CGGHRD.
!&gt;
!&gt; If JOB='S', then the Hessenberg-triangular pair (H,T) is
!&gt; also reduced to generalized Schur form,
!&gt;
!&gt;    H = Q*S*Z**H,  T = Q*P*Z**H,
!&gt;
!&gt; where Q and Z are unitary matrices, P and S are an upper triangular
!&gt; matrices.
!&gt;
!&gt; Optionally, the unitary matrix Q from the generalized Schur
!&gt; factorization may be postmultiplied into an input matrix Q1, and the
!&gt; unitary matrix Z may be postmultiplied into an input matrix Z1.
!&gt; If Q1 and Z1 are the unitary matrices from CGGHRD that reduced
!&gt; the matrix pair (A,B) to generalized upper Hessenberg form, then the
!&gt; output matrices Q1*Q and Z1*Z are the unitary factors from the
!&gt; generalized Schur factorization of (A,B):
!&gt;
!&gt;    A = (Q1*Q)*S*(Z1*Z)**H,  B = (Q1*Q)*P*(Z1*Z)**H.
!&gt;
!&gt; To avoid overflow, eigenvalues of the matrix pair (H,T) (equivalently,
!&gt; of (A,B)) are computed as a pair of values (alpha,beta), where alpha is
!&gt; complex and beta real.
!&gt; If beta is nonzero, lambda = alpha / beta is an eigenvalue of the
!&gt; generalized nonsymmetric eigenvalue problem (GNEP)
!&gt;    A*x = lambda*B*x
!&gt; and if alpha is nonzero, mu = beta / alpha is an eigenvalue of the
!&gt; alternate form of the GNEP
!&gt;    mu*A*y = B*y.
!&gt; Eigenvalues can be read directly from the generalized Schur
!&gt; form:
!&gt;   alpha = S(i,i), beta = P(i,i).
!&gt;
!&gt; Ref: C.B. Moler &amp; G.W. Stewart, , SIAM J. Numer. Anal., 10(1973),
!&gt;      pp. 241--256.
!&gt;
!&gt; Ref: B. Kagstrom, D. Kressner, , SIAM J. Numer.
!&gt;      Anal., 29(2006), pp. 199--227.
!&gt;
!&gt; Ref: T. Steel, D. Camps, K. Meerbergen, R. Vandebril 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTS</i></p>
<pre>!&gt;          WANTS is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Compute eigenvalues and the Schur form.
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (A,B) is returned;
!&gt;          = 'V': Q must contain an unitary matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Z is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (A,B) is returned;
!&gt;          = 'V': Z must contain an unitary matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of A which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix A.
!&gt;          On exit, if JOB = 'S', A contains the upper triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal of A matches that of S, but
!&gt;          the rest of A is unspecified.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, if JOB = 'S', B contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal of B matches that of P, but
!&gt;          the rest of B is unspecified.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array, dimension (N)
!&gt;          Each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = ALPHA(j) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the unitary matrix Q1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPQ = 'I', the unitary matrix of left Schur
!&gt;          vectors of (A,B), and if COMPQ = 'V', the unitary matrix
!&gt;          of left Schur vectors of (A,B).
!&gt;          Not referenced if COMPQ = 'N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1.
!&gt;          If COMPQ='V' or 'I', then LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix Z1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPZ = 'I', the unitary matrix of
!&gt;          right Schur vectors of (H,T), and if COMPZ = 'V', the
!&gt;          unitary matrix of right Schur vectors of (A,B).
!&gt;          Not referenced if COMPZ = 'N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If COMPZ='V' or 'I', then LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO &gt;= 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>REC</i></p>

<pre>!&gt;          REC is INTEGER
!&gt;             REC indicates the current recursion level. Should be set
!&gt;             to 0 on first call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (A,B) is not
!&gt;                     in Schur form, but ALPHA(i) and
!&gt;                     BETA(i), i=INFO+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>recursive subroutine dlaqz0 (character, intent(in) wants, character, intent(in) wantq, character, intent(in) wantz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, double precision, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, double precision, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, double precision, dimension( * ), intent(inout) alphar, double precision, dimension( * ), intent(inout) alphai, double precision, dimension( * ), intent(inout) beta, double precision, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, double precision, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, double precision, dimension( * ), intent(inout) work, integer, intent(in) lwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>DLAQZ0</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQZ0 computes the eigenvalues of a real matrix pair (H,T),
!&gt; where H is an upper Hessenberg matrix and T is upper triangular,
!&gt; using the double-shift QZ method.
!&gt; Matrix pairs of this type are produced by the reduction to
!&gt; generalized upper Hessenberg form of a real matrix pair (A,B):
!&gt;
!&gt;    A = Q1*H*Z1**T,  B = Q1*T*Z1**T,
!&gt;
!&gt; as computed by DGGHRD.
!&gt;
!&gt; If JOB='S', then the Hessenberg-triangular pair (H,T) is
!&gt; also reduced to generalized Schur form,
!&gt;
!&gt;    H = Q*S*Z**T,  T = Q*P*Z**T,
!&gt;
!&gt; where Q and Z are orthogonal matrices, P is an upper triangular
!&gt; matrix, and S is a quasi-triangular matrix with 1-by-1 and 2-by-2
!&gt; diagonal blocks.
!&gt;
!&gt; The 1-by-1 blocks correspond to real eigenvalues of the matrix pair
!&gt; (H,T) and the 2-by-2 blocks correspond to complex conjugate pairs of
!&gt; eigenvalues.
!&gt;
!&gt; Additionally, the 2-by-2 upper triangular diagonal blocks of P
!&gt; corresponding to 2-by-2 blocks of S are reduced to positive diagonal
!&gt; form, i.e., if S(j+1,j) is non-zero, then P(j+1,j) = P(j,j+1) = 0,
!&gt; P(j,j) &gt; 0, and P(j+1,j+1) &gt; 0.
!&gt;
!&gt; Optionally, the orthogonal matrix Q from the generalized Schur
!&gt; factorization may be postmultiplied into an input matrix Q1, and the
!&gt; orthogonal matrix Z may be postmultiplied into an input matrix Z1.
!&gt; If Q1 and Z1 are the orthogonal matrices from DGGHRD that reduced
!&gt; the matrix pair (A,B) to generalized upper Hessenberg form, then the
!&gt; output matrices Q1*Q and Z1*Z are the orthogonal factors from the
!&gt; generalized Schur factorization of (A,B):
!&gt;
!&gt;    A = (Q1*Q)*S*(Z1*Z)**T,  B = (Q1*Q)*P*(Z1*Z)**T.
!&gt;
!&gt; To avoid overflow, eigenvalues of the matrix pair (H,T) (equivalently,
!&gt; of (A,B)) are computed as a pair of values (alpha,beta), where alpha is
!&gt; complex and beta real.
!&gt; If beta is nonzero, lambda = alpha / beta is an eigenvalue of the
!&gt; generalized nonsymmetric eigenvalue problem (GNEP)
!&gt;    A*x = lambda*B*x
!&gt; and if alpha is nonzero, mu = beta / alpha is an eigenvalue of the
!&gt; alternate form of the GNEP
!&gt;    mu*A*y = B*y.
!&gt; Real eigenvalues can be read directly from the generalized Schur
!&gt; form:
!&gt;   alpha = S(i,i), beta = P(i,i).
!&gt;
!&gt; Ref: C.B. Moler &amp; G.W. Stewart, , SIAM J. Numer. Anal., 10(1973),
!&gt;      pp. 241--256.
!&gt;
!&gt; Ref: B. Kagstrom, D. Kressner, , SIAM J. Numer.
!&gt;      Anal., 29(2006), pp. 199--227.
!&gt;
!&gt; Ref: T. Steel, D. Camps, K. Meerbergen, R. Vandebril 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTS</i></p>
<pre>!&gt;          WANTS is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Compute eigenvalues and the Schur form.
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (A,B) is returned;
!&gt;          = 'V': Q must contain an orthogonal matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Z is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (A,B) is returned;
!&gt;          = 'V': Z must contain an orthogonal matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of A which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix A.
!&gt;          On exit, if JOB = 'S', A contains the upper quasi-triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal blocks of A match those of S, but
!&gt;          the rest of A is unspecified.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, if JOB = 'S', B contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization;
!&gt;          2-by-2 diagonal blocks of P corresponding to 2-by-2 blocks of S
!&gt;          are reduced to positive diagonal form, i.e., if A(j+1,j) is
!&gt;          non-zero, then B(j+1,j) = B(j,j+1) = 0, B(j,j) &gt; 0, and
!&gt;          B(j+1,j+1) &gt; 0.
!&gt;          If JOB = 'E', the diagonal blocks of B match those of P, but
!&gt;          the rest of B is unspecified.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is DOUBLE PRECISION array, dimension (N)
!&gt;          The real parts of each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is DOUBLE PRECISION array, dimension (N)
!&gt;          The imaginary parts of each scalar alpha defining an
!&gt;          eigenvalue of GNEP.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) = -ALPHAI(j).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = (ALPHAR(j),ALPHAI(j)) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the orthogonal matrix Q1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPQ = 'I', the orthogonal matrix of left Schur
!&gt;          vectors of (A,B), and if COMPQ = 'V', the orthogonal matrix
!&gt;          of left Schur vectors of (A,B).
!&gt;          Not referenced if COMPQ = 'N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1.
!&gt;          If COMPQ='V' or 'I', then LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the orthogonal matrix Z1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPZ = 'I', the orthogonal matrix of
!&gt;          right Schur vectors of (H,T), and if COMPZ = 'V', the
!&gt;          orthogonal matrix of right Schur vectors of (A,B).
!&gt;          Not referenced if COMPZ = 'N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If COMPZ='V' or 'I', then LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO &gt;= 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>REC</i></p>

<pre>!&gt;          REC is INTEGER
!&gt;             REC indicates the current recursion level. Should be set
!&gt;             to 0 on first call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (A,B) is not
!&gt;                     in Schur form, but ALPHAR(i), ALPHAI(i), and
!&gt;                     BETA(i), i=INFO+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>recursive subroutine slaqz0 (character, intent(in) wants, character, intent(in) wantq, character, intent(in) wantz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, real, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, real, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, real, dimension( * ), intent(inout) alphar, real, dimension( * ), intent(inout) alphai, real, dimension( * ), intent(inout) beta, real, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, real, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, real, dimension( * ), intent(inout) work, integer, intent(in) lwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>SLAQZ0</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQZ0 computes the eigenvalues of a real matrix pair (H,T),
!&gt; where H is an upper Hessenberg matrix and T is upper triangular,
!&gt; using the double-shift QZ method.
!&gt; Matrix pairs of this type are produced by the reduction to
!&gt; generalized upper Hessenberg form of a real matrix pair (A,B):
!&gt;
!&gt;    A = Q1*H*Z1**T,  B = Q1*T*Z1**T,
!&gt;
!&gt; as computed by SGGHRD.
!&gt;
!&gt; If JOB='S', then the Hessenberg-triangular pair (H,T) is
!&gt; also reduced to generalized Schur form,
!&gt;
!&gt;    H = Q*S*Z**T,  T = Q*P*Z**T,
!&gt;
!&gt; where Q and Z are orthogonal matrices, P is an upper triangular
!&gt; matrix, and S is a quasi-triangular matrix with 1-by-1 and 2-by-2
!&gt; diagonal blocks.
!&gt;
!&gt; The 1-by-1 blocks correspond to real eigenvalues of the matrix pair
!&gt; (H,T) and the 2-by-2 blocks correspond to complex conjugate pairs of
!&gt; eigenvalues.
!&gt;
!&gt; Additionally, the 2-by-2 upper triangular diagonal blocks of P
!&gt; corresponding to 2-by-2 blocks of S are reduced to positive diagonal
!&gt; form, i.e., if S(j+1,j) is non-zero, then P(j+1,j) = P(j,j+1) = 0,
!&gt; P(j,j) &gt; 0, and P(j+1,j+1) &gt; 0.
!&gt;
!&gt; Optionally, the orthogonal matrix Q from the generalized Schur
!&gt; factorization may be postmultiplied into an input matrix Q1, and the
!&gt; orthogonal matrix Z may be postmultiplied into an input matrix Z1.
!&gt; If Q1 and Z1 are the orthogonal matrices from SGGHRD that reduced
!&gt; the matrix pair (A,B) to generalized upper Hessenberg form, then the
!&gt; output matrices Q1*Q and Z1*Z are the orthogonal factors from the
!&gt; generalized Schur factorization of (A,B):
!&gt;
!&gt;    A = (Q1*Q)*S*(Z1*Z)**T,  B = (Q1*Q)*P*(Z1*Z)**T.
!&gt;
!&gt; To avoid overflow, eigenvalues of the matrix pair (H,T) (equivalently,
!&gt; of (A,B)) are computed as a pair of values (alpha,beta), where alpha is
!&gt; complex and beta real.
!&gt; If beta is nonzero, lambda = alpha / beta is an eigenvalue of the
!&gt; generalized nonsymmetric eigenvalue problem (GNEP)
!&gt;    A*x = lambda*B*x
!&gt; and if alpha is nonzero, mu = beta / alpha is an eigenvalue of the
!&gt; alternate form of the GNEP
!&gt;    mu*A*y = B*y.
!&gt; Real eigenvalues can be read directly from the generalized Schur
!&gt; form:
!&gt;   alpha = S(i,i), beta = P(i,i).
!&gt;
!&gt; Ref: C.B. Moler &amp; G.W. Stewart, , SIAM J. Numer. Anal., 10(1973),
!&gt;      pp. 241--256.
!&gt;
!&gt; Ref: B. Kagstrom, D. Kressner, , SIAM J. Numer.
!&gt;      Anal., 29(2006), pp. 199--227.
!&gt;
!&gt; Ref: T. Steel, D. Camps, K. Meerbergen, R. Vandebril 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTS</i></p>
<pre>!&gt;          WANTS is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Compute eigenvalues and the Schur form.
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (A,B) is returned;
!&gt;          = 'V': Q must contain an orthogonal matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Z is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (A,B) is returned;
!&gt;          = 'V': Z must contain an orthogonal matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of A which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix A.
!&gt;          On exit, if JOB = 'S', A contains the upper quasi-triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal blocks of A match those of S, but
!&gt;          the rest of A is unspecified.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, if JOB = 'S', B contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization;
!&gt;          2-by-2 diagonal blocks of P corresponding to 2-by-2 blocks of S
!&gt;          are reduced to positive diagonal form, i.e., if A(j+1,j) is
!&gt;          non-zero, then B(j+1,j) = B(j,j+1) = 0, B(j,j) &gt; 0, and
!&gt;          B(j+1,j+1) &gt; 0.
!&gt;          If JOB = 'E', the diagonal blocks of B match those of P, but
!&gt;          the rest of B is unspecified.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is REAL array, dimension (N)
!&gt;          The real parts of each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is REAL array, dimension (N)
!&gt;          The imaginary parts of each scalar alpha defining an
!&gt;          eigenvalue of GNEP.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) = -ALPHAI(j).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = (ALPHAR(j),ALPHAI(j)) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the orthogonal matrix Q1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPQ = 'I', the orthogonal matrix of left Schur
!&gt;          vectors of (A,B), and if COMPQ = 'V', the orthogonal matrix
!&gt;          of left Schur vectors of (A,B).
!&gt;          Not referenced if COMPQ = 'N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1.
!&gt;          If COMPQ='V' or 'I', then LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the orthogonal matrix Z1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPZ = 'I', the orthogonal matrix of
!&gt;          right Schur vectors of (H,T), and if COMPZ = 'V', the
!&gt;          orthogonal matrix of right Schur vectors of (A,B).
!&gt;          Not referenced if COMPZ = 'N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If COMPZ='V' or 'I', then LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO &gt;= 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>REC</i></p>

<pre>!&gt;          REC is INTEGER
!&gt;             REC indicates the current recursion level. Should be set
!&gt;             to 0 on first call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (A,B) is not
!&gt;                     in Schur form, but ALPHAR(i), ALPHAI(i), and
!&gt;                     BETA(i), i=INFO+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>recursive subroutine zlaqz0 (character, intent(in) wants, character, intent(in) wantq, character, intent(in) wantz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, complex*16, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, complex*16, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, complex*16, dimension( * ), intent(inout) alpha, complex*16, dimension( * ), intent(inout) beta, complex*16, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, complex*16, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, complex*16, dimension( * ), intent(inout) work, integer, intent(in) lwork, double precision, dimension( * ), intent(out) rwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>ZLAQZ0</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQZ0 computes the eigenvalues of a real matrix pair (H,T),
!&gt; where H is an upper Hessenberg matrix and T is upper triangular,
!&gt; using the double-shift QZ method.
!&gt; Matrix pairs of this type are produced by the reduction to
!&gt; generalized upper Hessenberg form of a real matrix pair (A,B):
!&gt;
!&gt;    A = Q1*H*Z1**H,  B = Q1*T*Z1**H,
!&gt;
!&gt; as computed by ZGGHRD.
!&gt;
!&gt; If JOB='S', then the Hessenberg-triangular pair (H,T) is
!&gt; also reduced to generalized Schur form,
!&gt;
!&gt;    H = Q*S*Z**H,  T = Q*P*Z**H,
!&gt;
!&gt; where Q and Z are unitary matrices, P and S are an upper triangular
!&gt; matrices.
!&gt;
!&gt; Optionally, the unitary matrix Q from the generalized Schur
!&gt; factorization may be postmultiplied into an input matrix Q1, and the
!&gt; unitary matrix Z may be postmultiplied into an input matrix Z1.
!&gt; If Q1 and Z1 are the unitary matrices from ZGGHRD that reduced
!&gt; the matrix pair (A,B) to generalized upper Hessenberg form, then the
!&gt; output matrices Q1*Q and Z1*Z are the unitary factors from the
!&gt; generalized Schur factorization of (A,B):
!&gt;
!&gt;    A = (Q1*Q)*S*(Z1*Z)**H,  B = (Q1*Q)*P*(Z1*Z)**H.
!&gt;
!&gt; To avoid overflow, eigenvalues of the matrix pair (H,T) (equivalently,
!&gt; of (A,B)) are computed as a pair of values (alpha,beta), where alpha is
!&gt; complex and beta real.
!&gt; If beta is nonzero, lambda = alpha / beta is an eigenvalue of the
!&gt; generalized nonsymmetric eigenvalue problem (GNEP)
!&gt;    A*x = lambda*B*x
!&gt; and if alpha is nonzero, mu = beta / alpha is an eigenvalue of the
!&gt; alternate form of the GNEP
!&gt;    mu*A*y = B*y.
!&gt; Eigenvalues can be read directly from the generalized Schur
!&gt; form:
!&gt;   alpha = S(i,i), beta = P(i,i).
!&gt;
!&gt; Ref: C.B. Moler &amp; G.W. Stewart, , SIAM J. Numer. Anal., 10(1973),
!&gt;      pp. 241--256.
!&gt;
!&gt; Ref: B. Kagstrom, D. Kressner, , SIAM J. Numer.
!&gt;      Anal., 29(2006), pp. 199--227.
!&gt;
!&gt; Ref: T. Steel, D. Camps, K. Meerbergen, R. Vandebril 
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTS</i></p>
<pre>!&gt;          WANTS is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Compute eigenvalues and the Schur form.
!&gt; </pre>
<p><i>WANTQ</i></p>

<pre>!&gt;          WANTQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (A,B) is returned;
!&gt;          = 'V': Q must contain an unitary matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Z is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (A,B) is returned;
!&gt;          = 'V': Z must contain an unitary matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of A which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix A.
!&gt;          On exit, if JOB = 'S', A contains the upper triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal blocks of A match those of S, but
!&gt;          the rest of A is unspecified.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, if JOB = 'S', B contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization;
!&gt;          If JOB = 'E', the diagonal blocks of B match those of P, but
!&gt;          the rest of B is unspecified.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array, dimension (N)
!&gt;          Each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = ALPHA(j) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the unitary matrix Q1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPQ = 'I', the unitary matrix of left Schur
!&gt;          vectors of (A,B), and if COMPQ = 'V', the unitary matrix
!&gt;          of left Schur vectors of (A,B).
!&gt;          Not referenced if COMPQ = 'N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1.
!&gt;          If COMPQ='V' or 'I', then LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix Z1 used in
!&gt;          the reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPZ = 'I', the unitary matrix of
!&gt;          right Schur vectors of (H,T), and if COMPZ = 'V', the
!&gt;          unitary matrix of right Schur vectors of (A,B).
!&gt;          Not referenced if COMPZ = 'N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If COMPZ='V' or 'I', then LDZ &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO &gt;= 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>REC</i></p>

<pre>!&gt;          REC is INTEGER
!&gt;             REC indicates the current recursion level. Should be set
!&gt;             to 0 on first call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (A,B) is not
!&gt;                     in Schur form, but ALPHA(i) and
!&gt;                     BETA(i), i=INFO+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
