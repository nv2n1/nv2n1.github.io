---
title: "gges3(3)"
name: "gges3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gges3/"
description: "gges3 – gges3: Schur form"
---

<p>gges3 – gges3: Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>subroutine cgges3 (jobvsl, jobvsr, sort, selctg, n, a, lda, b, ldb, sdim, alpha, beta, vsl, ldvsl, vsr, ldvsr, work, lwork, rwork, bwork, info)
CGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm) subroutine dgges3 (jobvsl, jobvsr, sort, selctg, n, a, lda, b, ldb, sdim, alphar, alphai, beta, vsl, ldvsl, vsr, ldvsr, work, lwork, bwork, info)
DGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm) subroutine sgges3 (jobvsl, jobvsr, sort, selctg, n, a, lda, b, ldb, sdim, alphar, alphai, beta, vsl, ldvsl, vsr, ldvsr, work, lwork, bwork, info)
SGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm) subroutine zgges3 (jobvsl, jobvsr, sort, selctg, n, a, lda, b, ldb, sdim, alpha, beta, vsl, ldvsl, vsr, ldvsr, work, lwork, rwork, bwork, info)
ZGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm)</code></pre> <h2>Function Documentation</h2> <h3>subroutine cgges3 (character jobvsl, character jobvsr, character sort, external selctg, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer sdim, complex, dimension( * ) alpha, complex, dimension( * ) beta, complex, dimension( ldvsl, * ) vsl, integer ldvsl, complex, dimension( ldvsr, * ) vsr, integer ldvsr, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> CGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGES3 computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, the generalized complex Schur
!&gt; form (S, T), and optionally left and/or right Schur vectors (VSL
!&gt; and VSR). This gives the generalized Schur factorization
!&gt;
!&gt;         (A,B) = ( (VSL)*S*(VSR)**H, (VSL)*T*(VSR)**H )
!&gt;
!&gt; where (VSR)**H is the conjugate-transpose of VSR.
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; triangular matrix S and the upper triangular matrix T. The leading
!&gt; columns of VSL and VSR then form an unitary basis for the
!&gt; corresponding left and right eigenspaces (deflating subspaces).
!&gt;
!&gt; (If only the generalized eigenvalues are needed, use the driver
!&gt; CGGEV instead, which is faster.)
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0, and even for both being zero.
!&gt;
!&gt; A pair of matrices (S,T) is in generalized complex Schur form if S
!&gt; and T are upper triangular and, in addition, the diagonal elements
!&gt; of T are non-negative real numbers.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVSL</i></p>
<pre>!&gt;          JOBVSL is CHARACTER*1
!&gt;          = 'N':  do not compute the left Schur vectors;
!&gt;          = 'V':  compute the left Schur vectors.
!&gt; </pre>
<p><i>JOBVSR</i></p>

<pre>!&gt;          JOBVSR is CHARACTER*1
!&gt;          = 'N':  do not compute the right Schur vectors;
!&gt;          = 'V':  compute the right Schur vectors.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the generalized Schur form.
!&gt;          = 'N':  Eigenvalues are not ordered;
!&gt;          = 'S':  Eigenvalues are ordered (see SELCTG).
!&gt; </pre>
<p><i>SELCTG</i></p>

<pre>!&gt;          SELCTG is a LOGICAL FUNCTION of two COMPLEX arguments
!&gt;          SELCTG must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'N', SELCTG is not referenced.
!&gt;          If SORT = 'S', SELCTG is used to select eigenvalues to sort
!&gt;          to the top left of the Schur form.
!&gt;          An eigenvalue ALPHA(j)/BETA(j) is selected if
!&gt;          SELCTG(ALPHA(j),BETA(j)) is true.
!&gt;
!&gt;          Note that a selected complex eigenvalue may no longer satisfy
!&gt;          SELCTG(ALPHA(j),BETA(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned), in this
!&gt;          case INFO is set to N+2 (See INFO below).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VSL, and VSR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the first of the pair of matrices.
!&gt;          On exit, A has been overwritten by its generalized Schur
!&gt;          form S.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, the second of the pair of matrices.
!&gt;          On exit, B has been overwritten by its generalized Schur
!&gt;          form T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues (after sorting)
!&gt;          for which SELCTG is true.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array, dimension (N)
!&gt;          On exit,  ALPHA(j)/BETA(j), j=1,...,N, will be the
!&gt;          generalized eigenvalues.  ALPHA(j), j=1,...,N  and  BETA(j),
!&gt;          j=1,...,N  are the diagonals of the complex Schur form (A,B)
!&gt;          output by CGGES3. The  BETA(j) will be non-negative real.
!&gt;
!&gt;          Note: the quotients ALPHA(j)/BETA(j) may easily over- or
!&gt;          underflow, and BETA(j) may even be zero.  Thus, the user
!&gt;          should avoid naively computing the ratio alpha/beta.
!&gt;          However, ALPHA will be always less than and usually
!&gt;          comparable with norm(A) in magnitude, and BETA always less
!&gt;          than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VSL</i></p>

<pre>!&gt;          VSL is COMPLEX array, dimension (LDVSL,N)
!&gt;          If JOBVSL = 'V', VSL will contain the left Schur vectors.
!&gt;          Not referenced if JOBVSL = 'N'.
!&gt; </pre>
<p><i>LDVSL</i></p>

<pre>!&gt;          LDVSL is INTEGER
!&gt;          The leading dimension of the matrix VSL. LDVSL &gt;= 1, and
!&gt;          if JOBVSL = 'V', LDVSL &gt;= N.
!&gt; </pre>
<p><i>VSR</i></p>

<pre>!&gt;          VSR is COMPLEX array, dimension (LDVSR,N)
!&gt;          If JOBVSR = 'V', VSR will contain the right Schur vectors.
!&gt;          Not referenced if JOBVSR = 'N'.
!&gt; </pre>
<p><i>LDVSR</i></p>

<pre>!&gt;          LDVSR is INTEGER
!&gt;          The leading dimension of the matrix VSR. LDVSR &gt;= 1, and
!&gt;          if JOBVSR = 'V', LDVSR &gt;= N.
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
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          Not referenced if SORT = 'N'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          =1,...,N:
!&gt;                The QZ iteration failed.  (A,B) are not in Schur
!&gt;                form, but ALPHA(j) and BETA(j) should be correct for
!&gt;                j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in CLAQZ0
!&gt;                =N+2: after reordering, roundoff changed values of
!&gt;                      some complex eigenvalues so that leading
!&gt;                      eigenvalues in the Generalized Schur form no
!&gt;                      longer satisfy SELCTG=.TRUE.  This could also
!&gt;                      be caused due to scaling.
!&gt;                =N+3: reordering failed in CTGSEN.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgges3 (character jobvsl, character jobvsr, character sort, external selctg, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer sdim, double precision, dimension( * ) alphar, double precision, dimension( * ) alphai, double precision, dimension( * ) beta, double precision, dimension( ldvsl, * ) vsl, integer ldvsl, double precision, dimension( ldvsr, * ) vsr, integer ldvsr, double precision, dimension( * ) work, integer lwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> DGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGES3 computes for a pair of N-by-N real nonsymmetric matrices (A,B),
!&gt; the generalized eigenvalues, the generalized real Schur form (S,T),
!&gt; optionally, the left and/or right matrices of Schur vectors (VSL and
!&gt; VSR). This gives the generalized Schur factorization
!&gt;
!&gt;          (A,B) = ( (VSL)*S*(VSR)**T, (VSL)*T*(VSR)**T )
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; quasi-triangular matrix S and the upper triangular matrix T.The
!&gt; leading columns of VSL and VSR then form an orthonormal basis for the
!&gt; corresponding left and right eigenspaces (deflating subspaces).
!&gt;
!&gt; (If only the generalized eigenvalues are needed, use the driver
!&gt; DGGEV instead, which is faster.)
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0 or both being zero.
!&gt;
!&gt; A pair of matrices (S,T) is in generalized real Schur form if T is
!&gt; upper triangular with non-negative diagonal and S is block upper
!&gt; triangular with 1-by-1 and 2-by-2 blocks.  1-by-1 blocks correspond
!&gt; to real generalized eigenvalues, while 2-by-2 blocks of S will be
!&gt;  by making the corresponding elements of T have the
!&gt; form:
!&gt;         [  a  0  ]
!&gt;         [  0  b  ]
!&gt;
!&gt; and the pair of corresponding 2-by-2 blocks in S and T will have a
!&gt; complex conjugate pair of generalized eigenvalues.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVSL</i></p>
<pre>!&gt;          JOBVSL is CHARACTER*1
!&gt;          = 'N':  do not compute the left Schur vectors;
!&gt;          = 'V':  compute the left Schur vectors.
!&gt; </pre>
<p><i>JOBVSR</i></p>

<pre>!&gt;          JOBVSR is CHARACTER*1
!&gt;          = 'N':  do not compute the right Schur vectors;
!&gt;          = 'V':  compute the right Schur vectors.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the generalized Schur form.
!&gt;          = 'N':  Eigenvalues are not ordered;
!&gt;          = 'S':  Eigenvalues are ordered (see SELCTG);
!&gt; </pre>
<p><i>SELCTG</i></p>

<pre>!&gt;          SELCTG is a LOGICAL FUNCTION of three DOUBLE PRECISION arguments
!&gt;          SELCTG must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'N', SELCTG is not referenced.
!&gt;          If SORT = 'S', SELCTG is used to select eigenvalues to sort
!&gt;          to the top left of the Schur form.
!&gt;          An eigenvalue (ALPHAR(j)+ALPHAI(j))/BETA(j) is selected if
!&gt;          SELCTG(ALPHAR(j),ALPHAI(j),BETA(j)) is true; i.e. if either
!&gt;          one of a complex conjugate pair of eigenvalues is selected,
!&gt;          then both complex eigenvalues are selected.
!&gt;
!&gt;          Note that in the ill-conditioned case, a selected complex
!&gt;          eigenvalue may no longer satisfy SELCTG(ALPHAR(j),ALPHAI(j),
!&gt;          BETA(j)) = .TRUE. after ordering. INFO is to be set to N+2
!&gt;          in this case.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VSL, and VSR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the first of the pair of matrices.
!&gt;          On exit, A has been overwritten by its generalized Schur
!&gt;          form S.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, the second of the pair of matrices.
!&gt;          On exit, B has been overwritten by its generalized Schur
!&gt;          form T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues (after sorting)
!&gt;          for which SELCTG is true.  (Complex conjugate pairs for which
!&gt;          SELCTG is true for either eigenvalue count as 2.)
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
!&gt;          be the generalized eigenvalues.  ALPHAR(j) + ALPHAI(j)*i,
!&gt;          and  BETA(j),j=1,...,N are the diagonals of the complex Schur
!&gt;          form (S,T) that would result if the 2-by-2 diagonal blocks of
!&gt;          the real Schur form of (A,B) were further reduced to
!&gt;          triangular form using 2-by-2 complex unitary transformations.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) negative.
!&gt;
!&gt;          Note: the quotients ALPHAR(j)/BETA(j) and ALPHAI(j)/BETA(j)
!&gt;          may easily over- or underflow, and BETA(j) may even be zero.
!&gt;          Thus, the user should avoid naively computing the ratio.
!&gt;          However, ALPHAR and ALPHAI will be always less than and
!&gt;          usually comparable with norm(A) in magnitude, and BETA always
!&gt;          less than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VSL</i></p>

<pre>!&gt;          VSL is DOUBLE PRECISION array, dimension (LDVSL,N)
!&gt;          If JOBVSL = 'V', VSL will contain the left Schur vectors.
!&gt;          Not referenced if JOBVSL = 'N'.
!&gt; </pre>
<p><i>LDVSL</i></p>

<pre>!&gt;          LDVSL is INTEGER
!&gt;          The leading dimension of the matrix VSL. LDVSL &gt;=1, and
!&gt;          if JOBVSL = 'V', LDVSL &gt;= N.
!&gt; </pre>
<p><i>VSR</i></p>

<pre>!&gt;          VSR is DOUBLE PRECISION array, dimension (LDVSR,N)
!&gt;          If JOBVSR = 'V', VSR will contain the right Schur vectors.
!&gt;          Not referenced if JOBVSR = 'N'.
!&gt; </pre>
<p><i>LDVSR</i></p>

<pre>!&gt;          LDVSR is INTEGER
!&gt;          The leading dimension of the matrix VSR. LDVSR &gt;= 1, and
!&gt;          if JOBVSR = 'V', LDVSR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= 6*N+16.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          Not referenced if SORT = 'N'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  (A,B) are not in Schur
!&gt;                form, but ALPHAR(j), ALPHAI(j), and BETA(j) should
!&gt;                be correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in DLAQZ0.
!&gt;                =N+2: after reordering, roundoff changed values of
!&gt;                      some complex eigenvalues so that leading
!&gt;                      eigenvalues in the Generalized Schur form no
!&gt;                      longer satisfy SELCTG=.TRUE.  This could also
!&gt;                      be caused due to scaling.
!&gt;                =N+3: reordering failed in DTGSEN.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgges3 (character jobvsl, character jobvsr, character sort, external selctg, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer sdim, real, dimension( * ) alphar, real, dimension( * ) alphai, real, dimension( * ) beta, real, dimension( ldvsl, * ) vsl, integer ldvsl, real, dimension( ldvsr, * ) vsr, integer ldvsr, real, dimension( * ) work, integer lwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> SGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGES3 computes for a pair of N-by-N real nonsymmetric matrices (A,B),
!&gt; the generalized eigenvalues, the generalized real Schur form (S,T),
!&gt; optionally, the left and/or right matrices of Schur vectors (VSL and
!&gt; VSR). This gives the generalized Schur factorization
!&gt;
!&gt;          (A,B) = ( (VSL)*S*(VSR)**T, (VSL)*T*(VSR)**T )
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; quasi-triangular matrix S and the upper triangular matrix T.The
!&gt; leading columns of VSL and VSR then form an orthonormal basis for the
!&gt; corresponding left and right eigenspaces (deflating subspaces).
!&gt;
!&gt; (If only the generalized eigenvalues are needed, use the driver
!&gt; SGGEV instead, which is faster.)
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0 or both being zero.
!&gt;
!&gt; A pair of matrices (S,T) is in generalized real Schur form if T is
!&gt; upper triangular with non-negative diagonal and S is block upper
!&gt; triangular with 1-by-1 and 2-by-2 blocks.  1-by-1 blocks correspond
!&gt; to real generalized eigenvalues, while 2-by-2 blocks of S will be
!&gt;  by making the corresponding elements of T have the
!&gt; form:
!&gt;         [  a  0  ]
!&gt;         [  0  b  ]
!&gt;
!&gt; and the pair of corresponding 2-by-2 blocks in S and T will have a
!&gt; complex conjugate pair of generalized eigenvalues.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVSL</i></p>
<pre>!&gt;          JOBVSL is CHARACTER*1
!&gt;          = 'N':  do not compute the left Schur vectors;
!&gt;          = 'V':  compute the left Schur vectors.
!&gt; </pre>
<p><i>JOBVSR</i></p>

<pre>!&gt;          JOBVSR is CHARACTER*1
!&gt;          = 'N':  do not compute the right Schur vectors;
!&gt;          = 'V':  compute the right Schur vectors.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the generalized Schur form.
!&gt;          = 'N':  Eigenvalues are not ordered;
!&gt;          = 'S':  Eigenvalues are ordered (see SELCTG);
!&gt; </pre>
<p><i>SELCTG</i></p>

<pre>!&gt;          SELCTG is a LOGICAL FUNCTION of three REAL arguments
!&gt;          SELCTG must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'N', SELCTG is not referenced.
!&gt;          If SORT = 'S', SELCTG is used to select eigenvalues to sort
!&gt;          to the top left of the Schur form.
!&gt;          An eigenvalue (ALPHAR(j)+ALPHAI(j))/BETA(j) is selected if
!&gt;          SELCTG(ALPHAR(j),ALPHAI(j),BETA(j)) is true; i.e. if either
!&gt;          one of a complex conjugate pair of eigenvalues is selected,
!&gt;          then both complex eigenvalues are selected.
!&gt;
!&gt;          Note that in the ill-conditioned case, a selected complex
!&gt;          eigenvalue may no longer satisfy SELCTG(ALPHAR(j),ALPHAI(j),
!&gt;          BETA(j)) = .TRUE. after ordering. INFO is to be set to N+2
!&gt;          in this case.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VSL, and VSR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the first of the pair of matrices.
!&gt;          On exit, A has been overwritten by its generalized Schur
!&gt;          form S.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, the second of the pair of matrices.
!&gt;          On exit, B has been overwritten by its generalized Schur
!&gt;          form T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues (after sorting)
!&gt;          for which SELCTG is true.  (Complex conjugate pairs for which
!&gt;          SELCTG is true for either eigenvalue count as 2.)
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
!&gt;          be the generalized eigenvalues.  ALPHAR(j) + ALPHAI(j)*i,
!&gt;          and  BETA(j),j=1,...,N are the diagonals of the complex Schur
!&gt;          form (S,T) that would result if the 2-by-2 diagonal blocks of
!&gt;          the real Schur form of (A,B) were further reduced to
!&gt;          triangular form using 2-by-2 complex unitary transformations.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) negative.
!&gt;
!&gt;          Note: the quotients ALPHAR(j)/BETA(j) and ALPHAI(j)/BETA(j)
!&gt;          may easily over- or underflow, and BETA(j) may even be zero.
!&gt;          Thus, the user should avoid naively computing the ratio.
!&gt;          However, ALPHAR and ALPHAI will be always less than and
!&gt;          usually comparable with norm(A) in magnitude, and BETA always
!&gt;          less than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VSL</i></p>

<pre>!&gt;          VSL is REAL array, dimension (LDVSL,N)
!&gt;          If JOBVSL = 'V', VSL will contain the left Schur vectors.
!&gt;          Not referenced if JOBVSL = 'N'.
!&gt; </pre>
<p><i>LDVSL</i></p>

<pre>!&gt;          LDVSL is INTEGER
!&gt;          The leading dimension of the matrix VSL. LDVSL &gt;=1, and
!&gt;          if JOBVSL = 'V', LDVSL &gt;= N.
!&gt; </pre>
<p><i>VSR</i></p>

<pre>!&gt;          VSR is REAL array, dimension (LDVSR,N)
!&gt;          If JOBVSR = 'V', VSR will contain the right Schur vectors.
!&gt;          Not referenced if JOBVSR = 'N'.
!&gt; </pre>
<p><i>LDVSR</i></p>

<pre>!&gt;          LDVSR is INTEGER
!&gt;          The leading dimension of the matrix VSR. LDVSR &gt;= 1, and
!&gt;          if JOBVSR = 'V', LDVSR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= 6*N+16.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          Not referenced if SORT = 'N'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = 1,...,N:
!&gt;                The QZ iteration failed.  (A,B) are not in Schur
!&gt;                form, but ALPHAR(j), ALPHAI(j), and BETA(j) should
!&gt;                be correct for j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in SLAQZ0.
!&gt;                =N+2: after reordering, roundoff changed values of
!&gt;                      some complex eigenvalues so that leading
!&gt;                      eigenvalues in the Generalized Schur form no
!&gt;                      longer satisfy SELCTG=.TRUE.  This could also
!&gt;                      be caused due to scaling.
!&gt;                =N+3: reordering failed in STGSEN.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgges3 (character jobvsl, character jobvsr, character sort, external selctg, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer sdim, complex*16, dimension( * ) alpha, complex*16, dimension( * ) beta, complex*16, dimension( ldvsl, * ) vsl, integer ldvsl, complex*16, dimension( ldvsr, * ) vsr, integer ldvsr, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> ZGGES3 computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices (blocked algorithm)</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGES3 computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, the generalized complex Schur
!&gt; form (S, T), and optionally left and/or right Schur vectors (VSL
!&gt; and VSR). This gives the generalized Schur factorization
!&gt;
!&gt;         (A,B) = ( (VSL)*S*(VSR)**H, (VSL)*T*(VSR)**H )
!&gt;
!&gt; where (VSR)**H is the conjugate-transpose of VSR.
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; triangular matrix S and the upper triangular matrix T. The leading
!&gt; columns of VSL and VSR then form an unitary basis for the
!&gt; corresponding left and right eigenspaces (deflating subspaces).
!&gt;
!&gt; (If only the generalized eigenvalues are needed, use the driver
!&gt; ZGGEV instead, which is faster.)
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0, and even for both being zero.
!&gt;
!&gt; A pair of matrices (S,T) is in generalized complex Schur form if S
!&gt; and T are upper triangular and, in addition, the diagonal elements
!&gt; of T are non-negative real numbers.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVSL</i></p>
<pre>!&gt;          JOBVSL is CHARACTER*1
!&gt;          = 'N':  do not compute the left Schur vectors;
!&gt;          = 'V':  compute the left Schur vectors.
!&gt; </pre>
<p><i>JOBVSR</i></p>

<pre>!&gt;          JOBVSR is CHARACTER*1
!&gt;          = 'N':  do not compute the right Schur vectors;
!&gt;          = 'V':  compute the right Schur vectors.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the generalized Schur form.
!&gt;          = 'N':  Eigenvalues are not ordered;
!&gt;          = 'S':  Eigenvalues are ordered (see SELCTG).
!&gt; </pre>
<p><i>SELCTG</i></p>

<pre>!&gt;          SELCTG is a LOGICAL FUNCTION of two COMPLEX*16 arguments
!&gt;          SELCTG must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'N', SELCTG is not referenced.
!&gt;          If SORT = 'S', SELCTG is used to select eigenvalues to sort
!&gt;          to the top left of the Schur form.
!&gt;          An eigenvalue ALPHA(j)/BETA(j) is selected if
!&gt;          SELCTG(ALPHA(j),BETA(j)) is true.
!&gt;
!&gt;          Note that a selected complex eigenvalue may no longer satisfy
!&gt;          SELCTG(ALPHA(j),BETA(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned), in this
!&gt;          case INFO is set to N+2 (See INFO below).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, VSL, and VSR.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the first of the pair of matrices.
!&gt;          On exit, A has been overwritten by its generalized Schur
!&gt;          form S.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, the second of the pair of matrices.
!&gt;          On exit, B has been overwritten by its generalized Schur
!&gt;          form T.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues (after sorting)
!&gt;          for which SELCTG is true.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array, dimension (N)
!&gt;          On exit,  ALPHA(j)/BETA(j), j=1,...,N, will be the
!&gt;          generalized eigenvalues.  ALPHA(j), j=1,...,N  and  BETA(j),
!&gt;          j=1,...,N  are the diagonals of the complex Schur form (A,B)
!&gt;          output by ZGGES3. The  BETA(j) will be non-negative real.
!&gt;
!&gt;          Note: the quotients ALPHA(j)/BETA(j) may easily over- or
!&gt;          underflow, and BETA(j) may even be zero.  Thus, the user
!&gt;          should avoid naively computing the ratio alpha/beta.
!&gt;          However, ALPHA will be always less than and usually
!&gt;          comparable with norm(A) in magnitude, and BETA always less
!&gt;          than and usually comparable with norm(B).
!&gt; </pre>
<p><i>VSL</i></p>

<pre>!&gt;          VSL is COMPLEX*16 array, dimension (LDVSL,N)
!&gt;          If JOBVSL = 'V', VSL will contain the left Schur vectors.
!&gt;          Not referenced if JOBVSL = 'N'.
!&gt; </pre>
<p><i>LDVSL</i></p>

<pre>!&gt;          LDVSL is INTEGER
!&gt;          The leading dimension of the matrix VSL. LDVSL &gt;= 1, and
!&gt;          if JOBVSL = 'V', LDVSL &gt;= N.
!&gt; </pre>
<p><i>VSR</i></p>

<pre>!&gt;          VSR is COMPLEX*16 array, dimension (LDVSR,N)
!&gt;          If JOBVSR = 'V', VSR will contain the right Schur vectors.
!&gt;          Not referenced if JOBVSR = 'N'.
!&gt; </pre>
<p><i>LDVSR</i></p>

<pre>!&gt;          LDVSR is INTEGER
!&gt;          The leading dimension of the matrix VSR. LDVSR &gt;= 1, and
!&gt;          if JOBVSR = 'V', LDVSR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,2*N)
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
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          Not referenced if SORT = 'N'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          =1,...,N:
!&gt;                The QZ iteration failed.  (A,B) are not in Schur
!&gt;                form, but ALPHA(j) and BETA(j) should be correct for
!&gt;                j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in ZLAQZ0
!&gt;                =N+2: after reordering, roundoff changed values of
!&gt;                      some complex eigenvalues so that leading
!&gt;                      eigenvalues in the Generalized Schur form no
!&gt;                      longer satisfy SELCTG=.TRUE.  This could also
!&gt;                      be caused due to scaling.
!&gt;                =N+3: reordering failed in ZTGSEN.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
