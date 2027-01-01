---
title: "ggevx(3)"
name: "ggevx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggevx/"
description: "ggevx – ggevx: eig, expert"
---

<p>ggevx – ggevx: eig, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggevx (balanc, jobvl, jobvr, sense, n, a, lda, b, ldb, alpha, beta, vl, ldvl, vr, ldvr, ilo, ihi, lscale, rscale, abnrm, bbnrm, rconde, rcondv, work, lwork, rwork, iwork, bwork, info) CGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine dggevx (balanc, jobvl, jobvr, sense, n, a, lda, b, ldb, alphar, alphai, beta, vl, ldvl, vr, ldvr, ilo, ihi, lscale, rscale, abnrm, bbnrm, rconde, rcondv, work, lwork, iwork, bwork, info) DGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine sggevx (balanc, jobvl, jobvr, sense, n, a, lda, b, ldb, alphar, alphai, beta, vl, ldvl, vr, ldvr, ilo, ihi, lscale, rscale, abnrm, bbnrm, rconde, rcondv, work, lwork, iwork, bwork, info) SGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine zggevx (balanc, jobvl, jobvr, sense, n, a, lda, b, ldb, alpha, beta, vl, ldvl, vr, ldvr, ilo, ihi, lscale, rscale, abnrm, bbnrm, rconde, rcondv, work, lwork, rwork, iwork, bwork, info) ZGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cggevx (character balanc, character jobvl, character jobvr, character sense, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) alpha, complex, dimension( * ) beta, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, real, dimension( * ) lscale, real, dimension( * ) rscale, real abnrm, real bbnrm, real, dimension( * ) rconde, real, dimension( * ) rcondv, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> CGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGEVX computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B) the generalized eigenvalues, and optionally, the left and/or
!&gt; right generalized eigenvectors.
!&gt;
!&gt; Optionally, it also computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; LSCALE, RSCALE, ABNRM, and BBNRM), reciprocal condition numbers for
!&gt; the eigenvalues (RCONDE), and reciprocal condition numbers for the
!&gt; right eigenvectors (RCONDV).
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar
!&gt; lambda or a ratio alpha/beta = lambda, such that A - lambda*B is
!&gt; singular. It is usually represented as the pair (alpha,beta), as
!&gt; there is a reasonable interpretation for beta=0, and even for both
!&gt; being zero.
!&gt;
!&gt; The right eigenvector v(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;                  A * v(j) = lambda(j) * B * v(j) .
!&gt; The left eigenvector u(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;                  u(j)**H * A  = lambda(j) * u(j)**H * B.
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Specifies the balance option to be performed:
!&gt;          = 'N':  do not diagonally scale or permute;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt;          Computed reciprocal condition numbers will be for the
!&gt;          matrices after permuting and/or balancing. Permuting does
!&gt;          not change condition numbers (in exact arithmetic), but
!&gt;          balancing does.
!&gt; </pre>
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
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': none are computed;
!&gt;          = 'E': computed for eigenvalues only;
!&gt;          = 'V': computed for eigenvectors only;
!&gt;          = 'B': computed for eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then A contains the first part of the complex Schur
!&gt;          form of the  versions of the input A and B.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then B contains the second part of the complex
!&gt;          Schur form of the  versions of the input A and B.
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
!&gt;          On exit, ALPHA(j)/BETA(j), j=1,...,N, will be the generalized
!&gt;          eigenvalues.
!&gt;
!&gt;          Note: the quotient ALPHA(j)/BETA(j) ) may easily over- or
!&gt;          underflow, and BETA(j) may even be zero.  Thus, the user
!&gt;          should avoid naively computing the ratio ALPHA/BETA.
!&gt;          However, ALPHA will be always less than and usually
!&gt;          comparable with norm(A) in magnitude, and BETA always less
!&gt;          than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left generalized eigenvectors u(j) are
!&gt;          stored one after another in the columns of VL, in the same
!&gt;          order as their eigenvalues.
!&gt;          Each eigenvector will be scaled so the largest component
!&gt;          will have abs(real part) + abs(imag. part) = 1.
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
!&gt;          Each eigenvector will be scaled so the largest component
!&gt;          will have abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If BALANC = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If PL(j) is the index of the
!&gt;          row interchanged with row j, and DL(j) is the scaling
!&gt;          factor applied to row j, then
!&gt;            LSCALE(j) = PL(j)  for j = 1,...,ILO-1
!&gt;                      = DL(j)  for j = ILO,...,IHI
!&gt;                      = PL(j)  for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If PR(j) is the index of the
!&gt;          column interchanged with column j, and DR(j) is the scaling
!&gt;          factor applied to column j, then
!&gt;            RSCALE(j) = PR(j)  for j = 1,...,ILO-1
!&gt;                      = DR(j)  for j = ILO,...,IHI
!&gt;                      = PR(j)  for j = IHI+1,...,N
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is REAL
!&gt;          The one-norm of the balanced matrix A.
!&gt; </pre>
<p><i>BBNRM</i></p>

<pre>!&gt;          BBNRM is REAL
!&gt;          The one-norm of the balanced matrix B.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL array, dimension (N)
!&gt;          If SENSE = 'E' or 'B', the reciprocal condition numbers of
!&gt;          the eigenvalues, stored in consecutive elements of the array.
!&gt;          If SENSE = 'N' or 'V', RCONDE is not referenced.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL array, dimension (N)
!&gt;          If SENSE = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the eigenvectors, stored in consecutive elements
!&gt;          of the array. If the eigenvalues cannot be reordered to
!&gt;          compute RCONDV(j), RCONDV(j) is set to 0; this can only occur
!&gt;          when the true value would be very small anyway.
!&gt;          If SENSE = 'N' or 'E', RCONDV is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,2*N).
!&gt;          If SENSE = 'E', LWORK &gt;= max(1,4*N).
!&gt;          If SENSE = 'V' or 'B', LWORK &gt;= max(1,2*N*N+2*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (lrwork)
!&gt;          lrwork must be at least max(1,6*N) if BALANC = 'S' or 'B',
!&gt;          and at least max(1,2*N) otherwise.
!&gt;          Real workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N+2)
!&gt;          If SENSE = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          If SENSE = 'N', BWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHA(j) and BETA(j) should be correct
!&gt;                for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in CHGEQZ.
!&gt;                =N+2: error return from CTGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Balancing a matrix pair (A,B) includes, first, permuting rows and
!&gt;  columns to isolate eigenvalues, second, applying diagonal similarity
!&gt;  transformation to the rows and columns to make the rows and columns
!&gt;  as close in norm as possible. The computed reciprocal condition
!&gt;  numbers correspond to the balanced matrix. Permuting rows and columns
!&gt;  will not change the condition numbers (in exact arithmetic) but
!&gt;  diagonal scaling will.  For further explanation of balancing, see
!&gt;  section 4.11.1.2 of LAPACK Users' Guide.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;       chord(w, lambda) &lt;= EPS * norm(ABNRM, BBNRM) / RCONDE(I)
!&gt;
!&gt;  An approximate error bound for the angle between the i-th computed
!&gt;  eigenvector VL(i) or VR(i) is given by
!&gt;
!&gt;       EPS * norm(ABNRM, BBNRM) / DIF(i).
!&gt;
!&gt;  For further explanation of the reciprocal condition numbers RCONDE
!&gt;  and RCONDV, see section 4.11 of LAPACK User's Guide.
!&gt; </pre> <h3>subroutine dggevx (character balanc, character jobvl, character jobvr, character sense, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) alphar, double precision, dimension( * ) alphai, double precision, dimension( * ) beta, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, double precision, dimension( * ) lscale, double precision, dimension( * ) rscale, double precision abnrm, double precision bbnrm, double precision, dimension( * ) rconde, double precision, dimension( * ) rcondv, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> DGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGEVX computes for a pair of N-by-N real nonsymmetric matrices (A,B)
!&gt; the generalized eigenvalues, and optionally, the left and/or right
!&gt; generalized eigenvectors.
!&gt;
!&gt; Optionally also, it computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; LSCALE, RSCALE, ABNRM, and BBNRM), reciprocal condition numbers for
!&gt; the eigenvalues (RCONDE), and reciprocal condition numbers for the
!&gt; right eigenvectors (RCONDV).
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
!&gt;                  A * v(j) = lambda(j) * B * v(j) .
!&gt;
!&gt; The left eigenvector u(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;
!&gt;                  u(j)**H * A  = lambda(j) * u(j)**H * B.
!&gt;
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Specifies the balance option to be performed.
!&gt;          = 'N':  do not diagonally scale or permute;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt;          Computed reciprocal condition numbers will be for the
!&gt;          matrices after permuting and/or balancing. Permuting does
!&gt;          not change condition numbers (in exact arithmetic), but
!&gt;          balancing does.
!&gt; </pre>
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
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': none are computed;
!&gt;          = 'E': computed for eigenvalues only;
!&gt;          = 'V': computed for eigenvectors only;
!&gt;          = 'B': computed for eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then A contains the first part of the real Schur
!&gt;          form of the  versions of the input A and B.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then B contains the second part of the real Schur
!&gt;          form of the  versions of the input A and B.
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
!&gt;          ALPHA/BETA. However, ALPHAR and ALPHAI will be always less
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
!&gt;          Each eigenvector will be scaled so the largest component have
!&gt;          abs(real part) + abs(imag. part) = 1.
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
!&gt;          Each eigenvector will be scaled so the largest component have
!&gt;          abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If BALANC = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If PL(j) is the index of the
!&gt;          row interchanged with row j, and DL(j) is the scaling
!&gt;          factor applied to row j, then
!&gt;            LSCALE(j) = PL(j)  for j = 1,...,ILO-1
!&gt;                      = DL(j)  for j = ILO,...,IHI
!&gt;                      = PL(j)  for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If PR(j) is the index of the
!&gt;          column interchanged with column j, and DR(j) is the scaling
!&gt;          factor applied to column j, then
!&gt;            RSCALE(j) = PR(j)  for j = 1,...,ILO-1
!&gt;                      = DR(j)  for j = ILO,...,IHI
!&gt;                      = PR(j)  for j = IHI+1,...,N
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is DOUBLE PRECISION
!&gt;          The one-norm of the balanced matrix A.
!&gt; </pre>
<p><i>BBNRM</i></p>

<pre>!&gt;          BBNRM is DOUBLE PRECISION
!&gt;          The one-norm of the balanced matrix B.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION array, dimension (N)
!&gt;          If SENSE = 'E' or 'B', the reciprocal condition numbers of
!&gt;          the eigenvalues, stored in consecutive elements of the array.
!&gt;          For a complex conjugate pair of eigenvalues two consecutive
!&gt;          elements of RCONDE are set to the same value. Thus RCONDE(j),
!&gt;          RCONDV(j), and the j-th columns of VL and VR all correspond
!&gt;          to the j-th eigenpair.
!&gt;          If SENSE = 'N or 'V', RCONDE is not referenced.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION array, dimension (N)
!&gt;          If SENSE = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the eigenvectors, stored in consecutive elements
!&gt;          of the array. For a complex eigenvector two consecutive
!&gt;          elements of RCONDV are set to the same value. If the
!&gt;          eigenvalues cannot be reordered to compute RCONDV(j),
!&gt;          RCONDV(j) is set to 0; this can only occur when the true
!&gt;          value would be very small anyway.
!&gt;          If SENSE = 'N' or 'E', RCONDV is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,2*N).
!&gt;          If BALANC = 'S' or 'B', or JOBVL = 'V', or JOBVR = 'V',
!&gt;          LWORK &gt;= max(1,6*N).
!&gt;          If SENSE = 'E' or 'B', LWORK &gt;= max(1,10*N).
!&gt;          If SENSE = 'V' or 'B', LWORK &gt;= 2*N*N+8*N+16.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N+6)
!&gt;          If SENSE = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          If SENSE = 'N', BWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHAR(j), ALPHAI(j), and BETA(j)
!&gt;                should be correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in DHGEQZ.
!&gt;                =N+2: error return from DTGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Balancing a matrix pair (A,B) includes, first, permuting rows and
!&gt;  columns to isolate eigenvalues, second, applying diagonal similarity
!&gt;  transformation to the rows and columns to make the rows and columns
!&gt;  as close in norm as possible. The computed reciprocal condition
!&gt;  numbers correspond to the balanced matrix. Permuting rows and columns
!&gt;  will not change the condition numbers (in exact arithmetic) but
!&gt;  diagonal scaling will.  For further explanation of balancing, see
!&gt;  section 4.11.1.2 of LAPACK Users' Guide.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;       chord(w, lambda) &lt;= EPS * norm(ABNRM, BBNRM) / RCONDE(I)
!&gt;
!&gt;  An approximate error bound for the angle between the i-th computed
!&gt;  eigenvector VL(i) or VR(i) is given by
!&gt;
!&gt;       EPS * norm(ABNRM, BBNRM) / DIF(i).
!&gt;
!&gt;  For further explanation of the reciprocal condition numbers RCONDE
!&gt;  and RCONDV, see section 4.11 of LAPACK User's Guide.
!&gt; </pre> <h3>subroutine sggevx (character balanc, character jobvl, character jobvr, character sense, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) alphar, real, dimension( * ) alphai, real, dimension( * ) beta, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, real, dimension( * ) lscale, real, dimension( * ) rscale, real abnrm, real bbnrm, real, dimension( * ) rconde, real, dimension( * ) rcondv, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> SGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGEVX computes for a pair of N-by-N real nonsymmetric matrices (A,B)
!&gt; the generalized eigenvalues, and optionally, the left and/or right
!&gt; generalized eigenvectors.
!&gt;
!&gt; Optionally also, it computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; LSCALE, RSCALE, ABNRM, and BBNRM), reciprocal condition numbers for
!&gt; the eigenvalues (RCONDE), and reciprocal condition numbers for the
!&gt; right eigenvectors (RCONDV).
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
!&gt;                  A * v(j) = lambda(j) * B * v(j) .
!&gt;
!&gt; The left eigenvector u(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;
!&gt;                  u(j)**H * A  = lambda(j) * u(j)**H * B.
!&gt;
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Specifies the balance option to be performed.
!&gt;          = 'N':  do not diagonally scale or permute;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt;          Computed reciprocal condition numbers will be for the
!&gt;          matrices after permuting and/or balancing. Permuting does
!&gt;          not change condition numbers (in exact arithmetic), but
!&gt;          balancing does.
!&gt; </pre>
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
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': none are computed;
!&gt;          = 'E': computed for eigenvalues only;
!&gt;          = 'V': computed for eigenvectors only;
!&gt;          = 'B': computed for eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then A contains the first part of the real Schur
!&gt;          form of the  versions of the input A and B.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then B contains the second part of the real Schur
!&gt;          form of the  versions of the input A and B.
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
!&gt;          ALPHA/BETA. However, ALPHAR and ALPHAI will be always less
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
!&gt;          Each eigenvector will be scaled so the largest component have
!&gt;          abs(real part) + abs(imag. part) = 1.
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
!&gt;          Each eigenvector will be scaled so the largest component have
!&gt;          abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If BALANC = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If PL(j) is the index of the
!&gt;          row interchanged with row j, and DL(j) is the scaling
!&gt;          factor applied to row j, then
!&gt;            LSCALE(j) = PL(j)  for j = 1,...,ILO-1
!&gt;                      = DL(j)  for j = ILO,...,IHI
!&gt;                      = PL(j)  for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If PR(j) is the index of the
!&gt;          column interchanged with column j, and DR(j) is the scaling
!&gt;          factor applied to column j, then
!&gt;            RSCALE(j) = PR(j)  for j = 1,...,ILO-1
!&gt;                      = DR(j)  for j = ILO,...,IHI
!&gt;                      = PR(j)  for j = IHI+1,...,N
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is REAL
!&gt;          The one-norm of the balanced matrix A.
!&gt; </pre>
<p><i>BBNRM</i></p>

<pre>!&gt;          BBNRM is REAL
!&gt;          The one-norm of the balanced matrix B.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL array, dimension (N)
!&gt;          If SENSE = 'E' or 'B', the reciprocal condition numbers of
!&gt;          the eigenvalues, stored in consecutive elements of the array.
!&gt;          For a complex conjugate pair of eigenvalues two consecutive
!&gt;          elements of RCONDE are set to the same value. Thus RCONDE(j),
!&gt;          RCONDV(j), and the j-th columns of VL and VR all correspond
!&gt;          to the j-th eigenpair.
!&gt;          If SENSE = 'N' or 'V', RCONDE is not referenced.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL array, dimension (N)
!&gt;          If SENSE = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the eigenvectors, stored in consecutive elements
!&gt;          of the array. For a complex eigenvector two consecutive
!&gt;          elements of RCONDV are set to the same value. If the
!&gt;          eigenvalues cannot be reordered to compute RCONDV(j),
!&gt;          RCONDV(j) is set to 0; this can only occur when the true
!&gt;          value would be very small anyway.
!&gt;          If SENSE = 'N' or 'E', RCONDV is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,2*N).
!&gt;          If BALANC = 'S' or 'B', or JOBVL = 'V', or JOBVR = 'V',
!&gt;          LWORK &gt;= max(1,6*N).
!&gt;          If SENSE = 'E', LWORK &gt;= max(1,10*N).
!&gt;          If SENSE = 'V' or 'B', LWORK &gt;= 2*N*N+8*N+16.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N+6)
!&gt;          If SENSE = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          If SENSE = 'N', BWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHAR(j), ALPHAI(j), and BETA(j)
!&gt;                should be correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in SHGEQZ.
!&gt;                =N+2: error return from STGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Balancing a matrix pair (A,B) includes, first, permuting rows and
!&gt;  columns to isolate eigenvalues, second, applying diagonal similarity
!&gt;  transformation to the rows and columns to make the rows and columns
!&gt;  as close in norm as possible. The computed reciprocal condition
!&gt;  numbers correspond to the balanced matrix. Permuting rows and columns
!&gt;  will not change the condition numbers (in exact arithmetic) but
!&gt;  diagonal scaling will.  For further explanation of balancing, see
!&gt;  section 4.11.1.2 of LAPACK Users' Guide.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;       chord(w, lambda) &lt;= EPS * norm(ABNRM, BBNRM) / RCONDE(I)
!&gt;
!&gt;  An approximate error bound for the angle between the i-th computed
!&gt;  eigenvector VL(i) or VR(i) is given by
!&gt;
!&gt;       EPS * norm(ABNRM, BBNRM) / DIF(i).
!&gt;
!&gt;  For further explanation of the reciprocal condition numbers RCONDE
!&gt;  and RCONDV, see section 4.11 of LAPACK User's Guide.
!&gt; </pre> <h3>subroutine zggevx (character balanc, character jobvl, character jobvr, character sense, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) alpha, complex*16, dimension( * ) beta, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, double precision, dimension( * ) lscale, double precision, dimension( * ) rscale, double precision abnrm, double precision bbnrm, double precision, dimension( * ) rconde, double precision, dimension( * ) rcondv, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> ZGGEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGEVX computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B) the generalized eigenvalues, and optionally, the left and/or
!&gt; right generalized eigenvectors.
!&gt;
!&gt; Optionally, it also computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; LSCALE, RSCALE, ABNRM, and BBNRM), reciprocal condition numbers for
!&gt; the eigenvalues (RCONDE), and reciprocal condition numbers for the
!&gt; right eigenvectors (RCONDV).
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar
!&gt; lambda or a ratio alpha/beta = lambda, such that A - lambda*B is
!&gt; singular. It is usually represented as the pair (alpha,beta), as
!&gt; there is a reasonable interpretation for beta=0, and even for both
!&gt; being zero.
!&gt;
!&gt; The right eigenvector v(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;                  A * v(j) = lambda(j) * B * v(j) .
!&gt; The left eigenvector u(j) corresponding to the eigenvalue lambda(j)
!&gt; of (A,B) satisfies
!&gt;                  u(j)**H * A  = lambda(j) * u(j)**H * B.
!&gt; where u(j)**H is the conjugate-transpose of u(j).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Specifies the balance option to be performed:
!&gt;          = 'N':  do not diagonally scale or permute;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt;          Computed reciprocal condition numbers will be for the
!&gt;          matrices after permuting and/or balancing. Permuting does
!&gt;          not change condition numbers (in exact arithmetic), but
!&gt;          balancing does.
!&gt; </pre>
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
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': none are computed;
!&gt;          = 'E': computed for eigenvalues only;
!&gt;          = 'V': computed for eigenvectors only;
!&gt;          = 'B': computed for eigenvalues and eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VL, and VR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the matrix A in the pair (A,B).
!&gt;          On exit, A has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then A contains the first part of the complex Schur
!&gt;          form of the  versions of the input A and B.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, the matrix B in the pair (A,B).
!&gt;          On exit, B has been overwritten. If JOBVL='V' or JOBVR='V'
!&gt;          or both, then B contains the second part of the complex
!&gt;          Schur form of the  versions of the input A and B.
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
!&gt;          On exit, ALPHA(j)/BETA(j), j=1,...,N, will be the generalized
!&gt;          eigenvalues.
!&gt;
!&gt;          Note: the quotient ALPHA(j)/BETA(j) ) may easily over- or
!&gt;          underflow, and BETA(j) may even be zero.  Thus, the user
!&gt;          should avoid naively computing the ratio ALPHA/BETA.
!&gt;          However, ALPHA will be always less than and usually
!&gt;          comparable with norm(A) in magnitude, and BETA always less
!&gt;          than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left generalized eigenvectors u(j) are
!&gt;          stored one after another in the columns of VL, in the same
!&gt;          order as their eigenvalues.
!&gt;          Each eigenvector will be scaled so the largest component
!&gt;          will have abs(real part) + abs(imag. part) = 1.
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
!&gt;          Each eigenvector will be scaled so the largest component
!&gt;          will have abs(real part) + abs(imag. part) = 1.
!&gt;          Not referenced if JOBVR = 'N'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the matrix VR. LDVR &gt;= 1, and
!&gt;          if JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If BALANC = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If PL(j) is the index of the
!&gt;          row interchanged with row j, and DL(j) is the scaling
!&gt;          factor applied to row j, then
!&gt;            LSCALE(j) = PL(j)  for j = 1,...,ILO-1
!&gt;                      = DL(j)  for j = ILO,...,IHI
!&gt;                      = PL(j)  for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If PR(j) is the index of the
!&gt;          column interchanged with column j, and DR(j) is the scaling
!&gt;          factor applied to column j, then
!&gt;            RSCALE(j) = PR(j)  for j = 1,...,ILO-1
!&gt;                      = DR(j)  for j = ILO,...,IHI
!&gt;                      = PR(j)  for j = IHI+1,...,N
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is DOUBLE PRECISION
!&gt;          The one-norm of the balanced matrix A.
!&gt; </pre>
<p><i>BBNRM</i></p>

<pre>!&gt;          BBNRM is DOUBLE PRECISION
!&gt;          The one-norm of the balanced matrix B.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION array, dimension (N)
!&gt;          If SENSE = 'E' or 'B', the reciprocal condition numbers of
!&gt;          the eigenvalues, stored in consecutive elements of the array.
!&gt;          If SENSE = 'N' or 'V', RCONDE is not referenced.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION array, dimension (N)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the eigenvectors, stored in consecutive elements
!&gt;          of the array. If the eigenvalues cannot be reordered to
!&gt;          compute RCONDV(j), RCONDV(j) is set to 0; this can only occur
!&gt;          when the true value would be very small anyway.
!&gt;          If SENSE = 'N' or 'E', RCONDV is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,2*N).
!&gt;          If SENSE = 'E', LWORK &gt;= max(1,4*N).
!&gt;          If SENSE = 'V' or 'B', LWORK &gt;= max(1,2*N*N+2*N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (lrwork)
!&gt;          lrwork must be at least max(1,6*N) if BALANC = 'S' or 'B',
!&gt;          and at least max(1,2*N) otherwise.
!&gt;          Real workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N+2)
!&gt;          If SENSE = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          If SENSE = 'N', BWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  No eigenvectors have been
!&gt;                calculated, but ALPHA(j) and BETA(j) should be correct
!&gt;                for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in ZHGEQZ.
!&gt;                =N+2: error return from ZTGEVC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Balancing a matrix pair (A,B) includes, first, permuting rows and
!&gt;  columns to isolate eigenvalues, second, applying diagonal similarity
!&gt;  transformation to the rows and columns to make the rows and columns
!&gt;  as close in norm as possible. The computed reciprocal condition
!&gt;  numbers correspond to the balanced matrix. Permuting rows and columns
!&gt;  will not change the condition numbers (in exact arithmetic) but
!&gt;  diagonal scaling will.  For further explanation of balancing, see
!&gt;  section 4.11.1.2 of LAPACK Users' Guide.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;       chord(w, lambda) &lt;= EPS * norm(ABNRM, BBNRM) / RCONDE(I)
!&gt;
!&gt;  An approximate error bound for the angle between the i-th computed
!&gt;  eigenvector VL(i) or VR(i) is given by
!&gt;
!&gt;       EPS * norm(ABNRM, BBNRM) / DIF(i).
!&gt;
!&gt;  For further explanation of the reciprocal condition numbers RCONDE
!&gt;  and RCONDV, see section 4.11 of LAPACK User's Guide.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
