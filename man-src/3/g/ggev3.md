---
title: "ggev3(3)"
name: "ggev3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggev3/"
description: "ggev3 – ggev3: eig"
---

<p>ggev3 – ggev3: eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>subroutine cggev3 (jobvl, jobvr, n, a, lda, b, ldb, alpha, beta, vl, ldvl, vr, ldvr, work, lwork, rwork, info)
CGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm) subroutine dggev3 (jobvl, jobvr, n, a, lda, b, ldb, alphar, alphai, beta, vl, ldvl, vr, ldvr, work, lwork, info)
DGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm) subroutine sggev3 (jobvl, jobvr, n, a, lda, b, ldb, alphar, alphai, beta, vl, ldvl, vr, ldvr, work, lwork, info)
SGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm) subroutine zggev3 (jobvl, jobvr, n, a, lda, b, ldb, alpha, beta, vl, ldvl, vr, ldvr, work, lwork, rwork, info)
ZGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm)</code></pre> <h2>Function Documentation</h2> <h3>subroutine cggev3 (character jobvl, character jobvr, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) alpha, complex, dimension( * ) beta, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGEV3 computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, and optionally, the left and/or
!&gt; right generalized eigenvectors.
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar
!&gt; lambda or a ratio alpha/beta = lambda, such that A - lambda*B is
!&gt; singular. It is usually represented as the pair (alpha,beta), as
!&gt; there is a reasonable interpretation for beta=0, and even for both
!&gt; being zero.
!&gt;
!&gt; The right generalized eigenvector v(j) corresponding to the
!&gt; generalized eigenvalue lambda(j) of (A,B) satisfies
!&gt;
!&gt;              A * v(j) = lambda(j) * B * v(j).
!&gt;
!&gt; The left generalized eigenvector u(j) corresponding to the
!&gt; generalized eigenvalues lambda(j) of (A,B) satisfies
!&gt;
!&gt;              u(j)**H * A = lambda(j) * u(j)**H * B
!&gt;
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N':  do not compute the left generalized eigenvectors;
!&gt;          = 'V':  compute the left generalized eigenvectors.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N':  do not compute the right generalized eigenvectors;
!&gt;          = 'V':  compute the right generalized eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array, dimension (N)
!&gt;          On exit, ALPHA(j)/BETA(j), j=1,...,N, will be the
!&gt;          generalized eigenvalues.
!&gt;
!&gt;          Note: the quotients ALPHA(j)/BETA(j) may easily over- or
!&gt;          underflow, and BETA(j) may even be zero.  Thus, the user
!&gt;          should avoid naively computing the ratio alpha/beta.
!&gt;          However, ALPHA will be always less than and usually
!&gt;          comparable with norm(A) in magnitude, and BETA always less
!&gt;          than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left generalized eigenvectors u(j) are
!&gt;          stored one after another in the columns of VL, in the same
!&gt;          order as their eigenvalues.
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVL = 'N'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the matrix VL. LDVL &gt;= 1, and
!&gt;          if JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right generalized eigenvectors v(j) are
!&gt;          stored one after another in the columns of VR, in the same
!&gt;          order as their eigenvalues.
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,2*N).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (8*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          =1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHA(j) and BETA(j) should be
!&gt;                correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other then QZ iteration failed in CHGEQZ,
!&gt;                =N+2: error return from CTGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dggev3 (character jobvl, character jobvr, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) alphar, double precision, dimension( * ) alphai, double precision, dimension( * ) beta, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGEV3 computes for a pair of N-by-N real nonsymmetric matrices (A,B)
!&gt; the generalized eigenvalues, and optionally, the left and/or right
!&gt; generalized eigenvectors.
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar
!&gt; lambda or a ratio alpha/beta = lambda, such that A - lambda*B is
!&gt; singular. It is usually represented as the pair (alpha,beta), as
!&gt; there is a reasonable interpretation for beta=0, and even for both
!&gt; being zero.
!&gt;
!&gt; The right eigenvector v(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;
!&gt;                  A * v(j) = lambda(j) * B * v(j).
!&gt;
!&gt; The left eigenvector u(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;
!&gt;                  u(j)**H * A  = lambda(j) * u(j)**H * B .
!&gt;
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N':  do not compute the left generalized eigenvectors;
!&gt;          = 'V':  compute the left generalized eigenvectors.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N':  do not compute the right generalized eigenvectors;
!&gt;          = 'V':  compute the right generalized eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit, (ALPHAR(j) + ALPHAI(j)*i)/BETA(j), j=1,...,N, will
!&gt;          be the generalized eigenvalues.  If ALPHAI(j) is zero, then
!&gt;          the j-th eigenvalue is real; if positive, then the j-th and
!&gt;          (j+1)-st eigenvalues are a complex conjugate pair, with
!&gt;          ALPHAI(j+1) negative.
!&gt;
!&gt;          Note: the quotients ALPHAR(j)/BETA(j) and ALPHAI(j)/BETA(j)
!&gt;          may easily over- or underflow, and BETA(j) may even be zero.
!&gt;          Thus, the user should avoid naively computing the ratio
!&gt;          alpha/beta.  However, ALPHAR and ALPHAI will be always less
!&gt;          than and usually comparable with norm(A) in magnitude, and
!&gt;          BETA always less than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order as
!&gt;          their eigenvalues. If the j-th eigenvalue is real, then
!&gt;          u(j) = VL(:,j), the j-th column of VL. If the j-th and
!&gt;          (j+1)-th eigenvalues form a complex conjugate pair, then
!&gt;          u(j) = VL(:,j)+i*VL(:,j+1) and u(j+1) = VL(:,j)-i*VL(:,j+1).
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part)+abs(imag. part)=1.
!&gt;          Not referenced if JOBVL = 'N'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the matrix VL. LDVL &gt;= 1, and
!&gt;          if JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order as
!&gt;          their eigenvalues. If the j-th eigenvalue is real, then
!&gt;          v(j) = VR(:,j), the j-th column of VR. If the j-th and
!&gt;          (j+1)-th eigenvalues form a complex conjugate pair, then
!&gt;          v(j) = VR(:,j)+i*VR(:,j+1) and v(j+1) = VR(:,j)-i*VR(:,j+1).
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part)+abs(imag. part)=1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER.
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,8*N).
!&gt;          For good performance, LWORK should generally be larger.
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
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHAR(j), ALPHAI(j), and BETA(j)
!&gt;                should be correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in DLAQZ0.
!&gt;                =N+2: error return from DTGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sggev3 (character jobvl, character jobvr, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) alphar, real, dimension( * ) alphai, real, dimension( * ) beta, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGEV3 computes for a pair of N-by-N real nonsymmetric matrices (A,B)
!&gt; the generalized eigenvalues, and optionally, the left and/or right
!&gt; generalized eigenvectors.
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar
!&gt; lambda or a ratio alpha/beta = lambda, such that A - lambda*B is
!&gt; singular. It is usually represented as the pair (alpha,beta), as
!&gt; there is a reasonable interpretation for beta=0, and even for both
!&gt; being zero.
!&gt;
!&gt; The right eigenvector v(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;
!&gt;                  A * v(j) = lambda(j) * B * v(j).
!&gt;
!&gt; The left eigenvector u(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;
!&gt;                  u(j)**H * A  = lambda(j) * u(j)**H * B .
!&gt;
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N':  do not compute the left generalized eigenvectors;
!&gt;          = 'V':  compute the left generalized eigenvectors.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N':  do not compute the right generalized eigenvectors;
!&gt;          = 'V':  compute the right generalized eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is REAL array, dimension (N)
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is REAL array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (N)
!&gt;          On exit, (ALPHAR(j) + ALPHAI(j)*i)/BETA(j), j=1,...,N, will
!&gt;          be the generalized eigenvalues.  If ALPHAI(j) is zero, then
!&gt;          the j-th eigenvalue is real; if positive, then the j-th and
!&gt;          (j+1)-st eigenvalues are a complex conjugate pair, with
!&gt;          ALPHAI(j+1) negative.
!&gt;
!&gt;          Note: the quotients ALPHAR(j)/BETA(j) and ALPHAI(j)/BETA(j)
!&gt;          may easily over- or underflow, and BETA(j) may even be zero.
!&gt;          Thus, the user should avoid naively computing the ratio
!&gt;          alpha/beta.  However, ALPHAR and ALPHAI will be always less
!&gt;          than and usually comparable with norm(A) in magnitude, and
!&gt;          BETA always less than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order as
!&gt;          their eigenvalues. If the j-th eigenvalue is real, then
!&gt;          u(j) = VL(:,j), the j-th column of VL. If the j-th and
!&gt;          (j+1)-th eigenvalues form a complex conjugate pair, then
!&gt;          u(j) = VL(:,j)+i*VL(:,j+1) and u(j+1) = VL(:,j)-i*VL(:,j+1).
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part)+abs(imag. part)=1.
!&gt;          Not referenced if JOBVL = 'N'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the matrix VL. LDVL &gt;= 1, and
!&gt;          if JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order as
!&gt;          their eigenvalues. If the j-th eigenvalue is real, then
!&gt;          v(j) = VR(:,j), the j-th column of VR. If the j-th and
!&gt;          (j+1)-th eigenvalues form a complex conjugate pair, then
!&gt;          v(j) = VR(:,j)+i*VR(:,j+1) and v(j+1) = VR(:,j)-i*VR(:,j+1).
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part)+abs(imag. part)=1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,8*N).
!&gt;          For good performance, LWORK should generally be larger.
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
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHAR(j), ALPHAI(j), and BETA(j)
!&gt;                should be correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in SLAQZ0.
!&gt;                =N+2: error return from STGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zggev3 (character jobvl, character jobvr, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) alpha, complex*16, dimension( * ) beta, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGGEV3 computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGEV3 computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, and optionally, the left and/or
!&gt; right generalized eigenvectors.
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar
!&gt; lambda or a ratio alpha/beta = lambda, such that A - lambda*B is
!&gt; singular. It is usually represented as the pair (alpha,beta), as
!&gt; there is a reasonable interpretation for beta=0, and even for both
!&gt; being zero.
!&gt;
!&gt; The right generalized eigenvector v(j) corresponding to the
!&gt; generalized eigenvalue lambda(j) of (A,B) satisfies
!&gt;
!&gt;              A * v(j) = lambda(j) * B * v(j).
!&gt;
!&gt; The left generalized eigenvector u(j) corresponding to the
!&gt; generalized eigenvalues lambda(j) of (A,B) satisfies
!&gt;
!&gt;              u(j)**H * A = lambda(j) * u(j)**H * B
!&gt;
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N':  do not compute the left generalized eigenvectors;
!&gt;          = 'V':  compute the left generalized eigenvectors.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N':  do not compute the right generalized eigenvectors;
!&gt;          = 'V':  compute the right generalized eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array, dimension (N)
!&gt;          On exit, ALPHA(j)/BETA(j), j=1,...,N, will be the
!&gt;          generalized eigenvalues.
!&gt;
!&gt;          Note: the quotients ALPHA(j)/BETA(j) may easily over- or
!&gt;          underflow, and BETA(j) may even be zero.  Thus, the user
!&gt;          should avoid naively computing the ratio alpha/beta.
!&gt;          However, ALPHA will be always less than and usually
!&gt;          comparable with norm(A) in magnitude, and BETA always less
!&gt;          than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left generalized eigenvectors u(j) are
!&gt;          stored one after another in the columns of VL, in the same
!&gt;          order as their eigenvalues.
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVL = 'N'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the matrix VL. LDVL &gt;= 1, and
!&gt;          if JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right generalized eigenvectors v(j) are
!&gt;          stored one after another in the columns of VR, in the same
!&gt;          order as their eigenvalues.
!&gt;          Each eigenvector is scaled so the largest component has
!&gt;          abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,2*N).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (8*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          =1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHA(j) and BETA(j) should be
!&gt;                correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other then QZ iteration failed in ZHGEQZ,
!&gt;                =N+2: error return from ZTGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
