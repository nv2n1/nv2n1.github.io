---
title: "hgeqz(3)"
name: "hgeqz"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hgeqz/"
description: "hgeqz – hgeqz: generalized Hessenberg eig"
---

<p>hgeqz – hgeqz: generalized Hessenberg eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chgeqz (job, compq, compz, n, ilo, ihi, h, ldh, t, ldt, alpha, beta, q, ldq, z, ldz, work, lwork, rwork, info) CHGEQZ subroutine dhgeqz (job, compq, compz, n, ilo, ihi, h, ldh, t, ldt, alphar, alphai, beta, q, ldq, z, ldz, work, lwork, info) DHGEQZ subroutine shgeqz (job, compq, compz, n, ilo, ihi, h, ldh, t, ldt, alphar, alphai, beta, q, ldq, z, ldz, work, lwork, info) SHGEQZ subroutine zhgeqz (job, compq, compz, n, ilo, ihi, h, ldh, t, ldt, alpha, beta, q, ldq, z, ldz, work, lwork, rwork, info) ZHGEQZ</p> <h2>Function Documentation</h2> <h3>subroutine chgeqz (character job, character compq, character compz, integer n, integer ilo, integer ihi, complex, dimension( ldh, * ) h, integer ldh, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) alpha, complex, dimension( * ) beta, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHGEQZ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHGEQZ computes the eigenvalues of a complex matrix pair (H,T),
!&gt; where H is an upper Hessenberg matrix and T is upper triangular,
!&gt; using the single-shift QZ method.
!&gt; Matrix pairs of this type are produced by the reduction to
!&gt; generalized upper Hessenberg form of a complex matrix pair (A,B):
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
!&gt; where Q and Z are unitary matrices and S and P are upper triangular.
!&gt;
!&gt; Optionally, the unitary matrix Q from the generalized Schur
!&gt; factorization may be postmultiplied into an input matrix Q1, and the
!&gt; unitary matrix Z may be postmultiplied into an input matrix Z1.
!&gt; If Q1 and Z1 are the unitary matrices from CGGHRD that reduced
!&gt; the matrix pair (A,B) to generalized Hessenberg form, then the output
!&gt; matrices Q1*Q and Z1*Z are the unitary factors from the generalized
!&gt; Schur factorization of (A,B):
!&gt;
!&gt;    A = (Q1*Q)*S*(Z1*Z)**H,  B = (Q1*Q)*P*(Z1*Z)**H.
!&gt;
!&gt; To avoid overflow, eigenvalues of the matrix pair (H,T)
!&gt; (equivalently, of (A,B)) are computed as a pair of complex values
!&gt; (alpha,beta).  If beta is nonzero, lambda = alpha / beta is an
!&gt; eigenvalue of the generalized nonsymmetric eigenvalue problem (GNEP)
!&gt;    A*x = lambda*B*x
!&gt; and if alpha is nonzero, mu = beta / alpha is an eigenvalue of the
!&gt; alternate form of the GNEP
!&gt;    mu*A*y = B*y.
!&gt; The values of alpha and beta for the i-th eigenvalue can be read
!&gt; directly from the generalized Schur form:  alpha = S(i,i),
!&gt; beta = P(i,i).
!&gt;
!&gt; Ref: C.B. Moler &amp; G.W. Stewart, , SIAM J. Numer. Anal., 10(1973),
!&gt;      pp. 241--256.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Computer eigenvalues and the Schur form.
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (H,T) is returned;
!&gt;          = 'V': Q must contain a unitary matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (H,T) is returned;
!&gt;          = 'V': Z must contain a unitary matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices H, T, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of H which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix H.
!&gt;          On exit, if JOB = 'S', H contains the upper triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal of H matches that of S, but
!&gt;          the rest of H is unspecified.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max( 1, N ).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT, N)
!&gt;          On entry, the N-by-N upper triangular matrix T.
!&gt;          On exit, if JOB = 'S', T contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal of T matches that of P, but
!&gt;          the rest of T is unspecified.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max( 1, N ).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array, dimension (N)
!&gt;          The complex scalars alpha that define the eigenvalues of
!&gt;          GNEP.  ALPHA(i) = S(i,i) in the generalized Schur
!&gt;          factorization.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array, dimension (N)
!&gt;          The real non-negative scalars beta that define the
!&gt;          eigenvalues of GNEP.  BETA(i) = P(i,i) in the generalized
!&gt;          Schur factorization.
!&gt;
!&gt;          Together, the quantities alpha = ALPHA(j) and beta = BETA(j)
!&gt;          represent the j-th eigenvalue of the matrix pair (A,B), in
!&gt;          one of the forms lambda = alpha/beta or mu = beta/alpha.
!&gt;          Since either lambda or mu may overflow, they should not,
!&gt;          in general, be computed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the unitary matrix Q1 used in the
!&gt;          reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPQ = 'I', the unitary matrix of left Schur
!&gt;          vectors of (H,T), and if COMPQ = 'V', the unitary matrix of
!&gt;          left Schur vectors of (A,B).
!&gt;          Not referenced if COMPQ = 'N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1.
!&gt;          If COMPQ='V' or 'I', then LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix Z1 used in the
!&gt;          reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPZ = 'I', the unitary matrix of right Schur
!&gt;          vectors of (H,T), and if COMPZ = 'V', the unitary matrix of
!&gt;          right Schur vectors of (A,B).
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (H,T) is not
!&gt;                     in Schur form, but ALPHA(i) and BETA(i),
!&gt;                     i=INFO+1,...,N should be correct.
!&gt;          = N+1,...,2*N: the shift calculation failed.  (H,T) is not
!&gt;                     in Schur form, but ALPHA(i) and BETA(i),
!&gt;                     i=INFO-N+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  We assume that complex ABS works as long as its value is less than
!&gt;  overflow.
!&gt; </pre> <h3>subroutine dhgeqz (character job, character compq, character compz, integer n, integer ilo, integer ihi, double precision, dimension( ldh, * ) h, integer ldh, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) alphar, double precision, dimension( * ) alphai, double precision, dimension( * ) beta, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DHGEQZ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DHGEQZ computes the eigenvalues of a real matrix pair (H,T),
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
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Compute eigenvalues and the Schur form.
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (H,T) is returned;
!&gt;          = 'V': Q must contain an orthogonal matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Z is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (H,T) is returned;
!&gt;          = 'V': Z must contain an orthogonal matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices H, T, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of H which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix H.
!&gt;          On exit, if JOB = 'S', H contains the upper quasi-triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal blocks of H match those of S, but
!&gt;          the rest of H is unspecified.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max( 1, N ).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT, N)
!&gt;          On entry, the N-by-N upper triangular matrix T.
!&gt;          On exit, if JOB = 'S', T contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization;
!&gt;          2-by-2 diagonal blocks of P corresponding to 2-by-2 blocks of S
!&gt;          are reduced to positive diagonal form, i.e., if H(j+1,j) is
!&gt;          non-zero, then T(j+1,j) = T(j,j+1) = 0, T(j,j) &gt; 0, and
!&gt;          T(j+1,j+1) &gt; 0.
!&gt;          If JOB = 'E', the diagonal blocks of T match those of P, but
!&gt;          the rest of T is unspecified.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max( 1, N ).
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
!&gt;          vectors of (H,T), and if COMPQ = 'V', the orthogonal matrix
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (H,T) is not
!&gt;                     in Schur form, but ALPHAR(i), ALPHAI(i), and
!&gt;                     BETA(i), i=INFO+1,...,N should be correct.
!&gt;          = N+1,...,2*N: the shift calculation failed.  (H,T) is not
!&gt;                     in Schur form, but ALPHAR(i), ALPHAI(i), and
!&gt;                     BETA(i), i=INFO-N+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Iteration counters:
!&gt;
!&gt;  JITER  -- counts iterations.
!&gt;  IITER  -- counts iterations run since ILAST was last
!&gt;            changed.  This is therefore reset only when a 1-by-1 or
!&gt;            2-by-2 block deflates off the bottom.
!&gt; </pre> <h3>subroutine shgeqz (character job, character compq, character compz, integer n, integer ilo, integer ihi, real, dimension( ldh, * ) h, integer ldh, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) alphar, real, dimension( * ) alphai, real, dimension( * ) beta, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SHGEQZ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SHGEQZ computes the eigenvalues of a real matrix pair (H,T),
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
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Compute eigenvalues and the Schur form.
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (H,T) is returned;
!&gt;          = 'V': Q must contain an orthogonal matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Z is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (H,T) is returned;
!&gt;          = 'V': Z must contain an orthogonal matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices H, T, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of H which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix H.
!&gt;          On exit, if JOB = 'S', H contains the upper quasi-triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal blocks of H match those of S, but
!&gt;          the rest of H is unspecified.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max( 1, N ).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT, N)
!&gt;          On entry, the N-by-N upper triangular matrix T.
!&gt;          On exit, if JOB = 'S', T contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization;
!&gt;          2-by-2 diagonal blocks of P corresponding to 2-by-2 blocks of S
!&gt;          are reduced to positive diagonal form, i.e., if H(j+1,j) is
!&gt;          non-zero, then T(j+1,j) = T(j,j+1) = 0, T(j,j) &gt; 0, and
!&gt;          T(j+1,j+1) &gt; 0.
!&gt;          If JOB = 'E', the diagonal blocks of T match those of P, but
!&gt;          the rest of T is unspecified.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max( 1, N ).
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
!&gt;          vectors of (H,T), and if COMPQ = 'V', the orthogonal matrix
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (H,T) is not
!&gt;                     in Schur form, but ALPHAR(i), ALPHAI(i), and
!&gt;                     BETA(i), i=INFO+1,...,N should be correct.
!&gt;          = N+1,...,2*N: the shift calculation failed.  (H,T) is not
!&gt;                     in Schur form, but ALPHAR(i), ALPHAI(i), and
!&gt;                     BETA(i), i=INFO-N+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Iteration counters:
!&gt;
!&gt;  JITER  -- counts iterations.
!&gt;  IITER  -- counts iterations run since ILAST was last
!&gt;            changed.  This is therefore reset only when a 1-by-1 or
!&gt;            2-by-2 block deflates off the bottom.
!&gt; </pre> <h3>subroutine zhgeqz (character job, character compq, character compz, integer n, integer ilo, integer ihi, complex*16, dimension( ldh, * ) h, integer ldh, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) alpha, complex*16, dimension( * ) beta, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHGEQZ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHGEQZ computes the eigenvalues of a complex matrix pair (H,T),
!&gt; where H is an upper Hessenberg matrix and T is upper triangular,
!&gt; using the single-shift QZ method.
!&gt; Matrix pairs of this type are produced by the reduction to
!&gt; generalized upper Hessenberg form of a complex matrix pair (A,B):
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
!&gt; where Q and Z are unitary matrices and S and P are upper triangular.
!&gt;
!&gt; Optionally, the unitary matrix Q from the generalized Schur
!&gt; factorization may be postmultiplied into an input matrix Q1, and the
!&gt; unitary matrix Z may be postmultiplied into an input matrix Z1.
!&gt; If Q1 and Z1 are the unitary matrices from ZGGHRD that reduced
!&gt; the matrix pair (A,B) to generalized Hessenberg form, then the output
!&gt; matrices Q1*Q and Z1*Z are the unitary factors from the generalized
!&gt; Schur factorization of (A,B):
!&gt;
!&gt;    A = (Q1*Q)*S*(Z1*Z)**H,  B = (Q1*Q)*P*(Z1*Z)**H.
!&gt;
!&gt; To avoid overflow, eigenvalues of the matrix pair (H,T)
!&gt; (equivalently, of (A,B)) are computed as a pair of complex values
!&gt; (alpha,beta).  If beta is nonzero, lambda = alpha / beta is an
!&gt; eigenvalue of the generalized nonsymmetric eigenvalue problem (GNEP)
!&gt;    A*x = lambda*B*x
!&gt; and if alpha is nonzero, mu = beta / alpha is an eigenvalue of the
!&gt; alternate form of the GNEP
!&gt;    mu*A*y = B*y.
!&gt; The values of alpha and beta for the i-th eigenvalue can be read
!&gt; directly from the generalized Schur form:  alpha = S(i,i),
!&gt; beta = P(i,i).
!&gt;
!&gt; Ref: C.B. Moler &amp; G.W. Stewart, , SIAM J. Numer. Anal., 10(1973),
!&gt;      pp. 241--256.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          = 'E': Compute eigenvalues only;
!&gt;          = 'S': Computer eigenvalues and the Schur form.
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': Left Schur vectors (Q) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Q
!&gt;                 of left Schur vectors of (H,T) is returned;
!&gt;          = 'V': Q must contain a unitary matrix Q1 on entry and
!&gt;                 the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': Right Schur vectors (Z) are not computed;
!&gt;          = 'I': Q is initialized to the unit matrix and the matrix Z
!&gt;                 of right Schur vectors of (H,T) is returned;
!&gt;          = 'V': Z must contain a unitary matrix Z1 on entry and
!&gt;                 the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices H, T, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of H which are in
!&gt;          Hessenberg form.  It is assumed that A is already upper
!&gt;          triangular in rows and columns 1:ILO-1 and IHI+1:N.
!&gt;          If N &gt; 0, 1 &lt;= ILO &lt;= IHI &lt;= N; if N = 0, ILO=1 and IHI=0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH, N)
!&gt;          On entry, the N-by-N upper Hessenberg matrix H.
!&gt;          On exit, if JOB = 'S', H contains the upper triangular
!&gt;          matrix S from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal of H matches that of S, but
!&gt;          the rest of H is unspecified.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max( 1, N ).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT, N)
!&gt;          On entry, the N-by-N upper triangular matrix T.
!&gt;          On exit, if JOB = 'S', T contains the upper triangular
!&gt;          matrix P from the generalized Schur factorization.
!&gt;          If JOB = 'E', the diagonal of T matches that of P, but
!&gt;          the rest of T is unspecified.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= max( 1, N ).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array, dimension (N)
!&gt;          The complex scalars alpha that define the eigenvalues of
!&gt;          GNEP.  ALPHA(i) = S(i,i) in the generalized Schur
!&gt;          factorization.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array, dimension (N)
!&gt;          The real non-negative scalars beta that define the
!&gt;          eigenvalues of GNEP.  BETA(i) = P(i,i) in the generalized
!&gt;          Schur factorization.
!&gt;
!&gt;          Together, the quantities alpha = ALPHA(j) and beta = BETA(j)
!&gt;          represent the j-th eigenvalue of the matrix pair (A,B), in
!&gt;          one of the forms lambda = alpha/beta or mu = beta/alpha.
!&gt;          Since either lambda or mu may overflow, they should not,
!&gt;          in general, be computed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the unitary matrix Q1 used in the
!&gt;          reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPQ = 'I', the unitary matrix of left Schur
!&gt;          vectors of (H,T), and if COMPQ = 'V', the unitary matrix of
!&gt;          left Schur vectors of (A,B).
!&gt;          Not referenced if COMPQ = 'N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1.
!&gt;          If COMPQ='V' or 'I', then LDQ &gt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix Z1 used in the
!&gt;          reduction of (A,B) to generalized Hessenberg form.
!&gt;          On exit, if COMPZ = 'I', the unitary matrix of right Schur
!&gt;          vectors of (H,T), and if COMPZ = 'V', the unitary matrix of
!&gt;          right Schur vectors of (A,B).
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

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1,...,N: the QZ iteration did not converge.  (H,T) is not
!&gt;                     in Schur form, but ALPHA(i) and BETA(i),
!&gt;                     i=INFO+1,...,N should be correct.
!&gt;          = N+1,...,2*N: the shift calculation failed.  (H,T) is not
!&gt;                     in Schur form, but ALPHA(i) and BETA(i),
!&gt;                     i=INFO-N+1,...,N should be correct.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  We assume that complex ABS works as long as its value is less than
!&gt;  overflow.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
