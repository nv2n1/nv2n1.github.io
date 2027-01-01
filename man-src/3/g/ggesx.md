---
title: "ggesx(3)"
name: "ggesx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggesx/"
description: "ggesx – ggesx: Schur form, expert"
---

<p>ggesx – ggesx: Schur form, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggesx (jobvsl, jobvsr, sort, selctg, sense, n, a, lda, b, ldb, sdim, alpha, beta, vsl, ldvsl, vsr, ldvsr, rconde, rcondv, work, lwork, rwork, iwork, liwork, bwork, info) CGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine dggesx (jobvsl, jobvsr, sort, selctg, sense, n, a, lda, b, ldb, sdim, alphar, alphai, beta, vsl, ldvsl, vsr, ldvsr, rconde, rcondv, work, lwork, iwork, liwork, bwork, info) DGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine sggesx (jobvsl, jobvsr, sort, selctg, sense, n, a, lda, b, ldb, sdim, alphar, alphai, beta, vsl, ldvsl, vsr, ldvsr, rconde, rcondv, work, lwork, iwork, liwork, bwork, info) SGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine zggesx (jobvsl, jobvsr, sort, selctg, sense, n, a, lda, b, ldb, sdim, alpha, beta, vsl, ldvsl, vsr, ldvsr, rconde, rcondv, work, lwork, rwork, iwork, liwork, bwork, info) ZGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cggesx (character jobvsl, character jobvsr, character sort, external selctg, character sense, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer sdim, complex, dimension( * ) alpha, complex, dimension( * ) beta, complex, dimension( ldvsl, * ) vsl, integer ldvsl, complex, dimension( ldvsr, * ) vsr, integer ldvsr, real, dimension( 2 ) rconde, real, dimension( 2 ) rcondv, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer liwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> CGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGESX computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, the complex Schur form (S,T),
!&gt; and, optionally, the left and/or right matrices of Schur vectors (VSL
!&gt; and VSR).  This gives the generalized Schur factorization
!&gt;
!&gt;      (A,B) = ( (VSL) S (VSR)**H, (VSL) T (VSR)**H )
!&gt;
!&gt; where (VSR)**H is the conjugate-transpose of VSR.
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; triangular matrix S and the upper triangular matrix T; computes
!&gt; a reciprocal condition number for the average of the selected
!&gt; eigenvalues (RCONDE); and computes a reciprocal condition number for
!&gt; the right and left deflating subspaces corresponding to the selected
!&gt; eigenvalues (RCONDV). The leading columns of VSL and VSR then form
!&gt; an orthonormal basis for the corresponding left and right eigenspaces
!&gt; (deflating subspaces).
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0 or for both being zero.
!&gt;
!&gt; A pair of matrices (S,T) is in generalized complex Schur form if T is
!&gt; upper triangular with non-negative diagonal and S is upper
!&gt; triangular.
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
!&gt;          Note that a selected complex eigenvalue may no longer satisfy
!&gt;          SELCTG(ALPHA(j),BETA(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned), in this
!&gt;          case INFO is set to N+3 see INFO below).
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N':  None are computed;
!&gt;          = 'E':  Computed for average of selected eigenvalues only;
!&gt;          = 'V':  Computed for selected deflating subspaces only;
!&gt;          = 'B':  Computed for both.
!&gt;          If SENSE = 'E', 'V', or 'B', SORT must equal 'S'.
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
!&gt;          On exit, ALPHA(j)/BETA(j), j=1,...,N, will be the
!&gt;          generalized eigenvalues.  ALPHA(j) and BETA(j),j=1,...,N  are
!&gt;          the diagonals of the complex Schur form (S,T).  BETA(j) will
!&gt;          be non-negative real.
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
!&gt;          The leading dimension of the matrix VSL. LDVSL &gt;=1, and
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
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL array, dimension ( 2 )
!&gt;          If SENSE = 'E' or 'B', RCONDE(1) and RCONDE(2) contain the
!&gt;          reciprocal condition numbers for the average of the selected
!&gt;          eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL array, dimension ( 2 )
!&gt;          If SENSE = 'V' or 'B', RCONDV(1) and RCONDV(2) contain the
!&gt;          reciprocal condition number for the selected deflating
!&gt;          subspaces.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else if SENSE = 'E', 'V', or 'B',
!&gt;          LWORK &gt;= MAX(1,2*N,2*SDIM*(N-SDIM)), else
!&gt;          LWORK &gt;= MAX(1,2*N).  Note that 2*SDIM*(N-SDIM) &lt;= N*N/2.
!&gt;          Note also that an error is only returned if
!&gt;          LWORK &lt; MAX(1,2*N), but if SENSE = 'E' or 'V' or 'B' this may
!&gt;          not be large enough.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the bound on the optimal size of the WORK
!&gt;          array and the minimum size of the IWORK array, returns these
!&gt;          values as the first entries of the WORK and IWORK arrays, and
!&gt;          no error message related to LWORK or LIWORK is issued by
!&gt;          XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension ( 8*N )
!&gt;          Real workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the minimum LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SENSE = 'N' or N = 0, LIWORK &gt;= 1, otherwise
!&gt;          LIWORK &gt;= N+2.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the bound on the optimal size of the
!&gt;          WORK array and the minimum size of the IWORK array, returns
!&gt;          these values as the first entries of the WORK and IWORK
!&gt;          arrays, and no error message related to LWORK or LIWORK is
!&gt;          issued by XERBLA.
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
!&gt;                form, but ALPHA(j) and BETA(j) should be correct for
!&gt;                j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in CHGEQZ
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

<p>NAG Ltd.</p> <h3>subroutine dggesx (character jobvsl, character jobvsr, character sort, external selctg, character sense, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer sdim, double precision, dimension( * ) alphar, double precision, dimension( * ) alphai, double precision, dimension( * ) beta, double precision, dimension( ldvsl, * ) vsl, integer ldvsl, double precision, dimension( ldvsr, * ) vsr, integer ldvsr, double precision, dimension( 2 ) rconde, double precision, dimension( 2 ) rcondv, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> DGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGESX computes for a pair of N-by-N real nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, the real Schur form (S,T), and,
!&gt; optionally, the left and/or right matrices of Schur vectors (VSL and
!&gt; VSR).  This gives the generalized Schur factorization
!&gt;
!&gt;      (A,B) = ( (VSL) S (VSR)**T, (VSL) T (VSR)**T )
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; quasi-triangular matrix S and the upper triangular matrix T; computes
!&gt; a reciprocal condition number for the average of the selected
!&gt; eigenvalues (RCONDE); and computes a reciprocal condition number for
!&gt; the right and left deflating subspaces corresponding to the selected
!&gt; eigenvalues (RCONDV). The leading columns of VSL and VSR then form
!&gt; an orthonormal basis for the corresponding left and right eigenspaces
!&gt; (deflating subspaces).
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0 or for both being zero.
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
!&gt;          = 'S':  Eigenvalues are ordered (see SELCTG).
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
!&gt;          Note that a selected complex eigenvalue may no longer satisfy
!&gt;          SELCTG(ALPHAR(j),ALPHAI(j),BETA(j)) = .TRUE. after ordering,
!&gt;          since ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned), in this
!&gt;          case INFO is set to N+3.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N':  None are computed;
!&gt;          = 'E':  Computed for average of selected eigenvalues only;
!&gt;          = 'V':  Computed for selected deflating subspaces only;
!&gt;          = 'B':  Computed for both.
!&gt;          If SENSE = 'E', 'V', or 'B', SORT must equal 'S'.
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
!&gt;          be the generalized eigenvalues.  ALPHAR(j) + ALPHAI(j)*i
!&gt;          and BETA(j),j=1,...,N  are the diagonals of the complex Schur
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
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION array, dimension ( 2 )
!&gt;          If SENSE = 'E' or 'B', RCONDE(1) and RCONDE(2) contain the
!&gt;          reciprocal condition numbers for the average of the selected
!&gt;          eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION array, dimension ( 2 )
!&gt;          If SENSE = 'V' or 'B', RCONDV(1) and RCONDV(2) contain the
!&gt;          reciprocal condition numbers for the selected deflating
!&gt;          subspaces.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else if SENSE = 'E', 'V', or 'B',
!&gt;          LWORK &gt;= max( 8*N, 6*N+16, 2*SDIM*(N-SDIM) ), else
!&gt;          LWORK &gt;= max( 8*N, 6*N+16 ).
!&gt;          Note that 2*SDIM*(N-SDIM) &lt;= N*N/2.
!&gt;          Note also that an error is only returned if
!&gt;          LWORK &lt; max( 8*N, 6*N+16), but if SENSE = 'E' or 'V' or 'B'
!&gt;          this may not be large enough.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the bound on the optimal size of the WORK
!&gt;          array and the minimum size of the IWORK array, returns these
!&gt;          values as the first entries of the WORK and IWORK arrays, and
!&gt;          no error message related to LWORK or LIWORK is issued by
!&gt;          XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the minimum LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If SENSE = 'N' or N = 0, LIWORK &gt;= 1, otherwise
!&gt;          LIWORK &gt;= N+6.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the bound on the optimal size of the
!&gt;          WORK array and the minimum size of the IWORK array, returns
!&gt;          these values as the first entries of the WORK and IWORK
!&gt;          arrays, and no error message related to LWORK or LIWORK is
!&gt;          issued by XERBLA.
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
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in DHGEQZ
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  An approximate (asymptotic) bound on the average absolute error of
!&gt;  the selected eigenvalues is
!&gt;
!&gt;       EPS * norm((A, B)) / RCONDE( 1 ).
!&gt;
!&gt;  An approximate (asymptotic) bound on the maximum angular error in
!&gt;  the computed deflating subspaces is
!&gt;
!&gt;       EPS * norm((A, B)) / RCONDV( 2 ).
!&gt;
!&gt;  See LAPACK User's Guide, section 4.11 for more information.
!&gt; </pre> <h3>subroutine sggesx (character jobvsl, character jobvsr, character sort, external selctg, character sense, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer sdim, real, dimension( * ) alphar, real, dimension( * ) alphai, real, dimension( * ) beta, real, dimension( ldvsl, * ) vsl, integer ldvsl, real, dimension( ldvsr, * ) vsr, integer ldvsr, real, dimension( 2 ) rconde, real, dimension( 2 ) rcondv, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> SGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGESX computes for a pair of N-by-N real nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, the real Schur form (S,T), and,
!&gt; optionally, the left and/or right matrices of Schur vectors (VSL and
!&gt; VSR).  This gives the generalized Schur factorization
!&gt;
!&gt;      (A,B) = ( (VSL) S (VSR)**T, (VSL) T (VSR)**T )
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; quasi-triangular matrix S and the upper triangular matrix T; computes
!&gt; a reciprocal condition number for the average of the selected
!&gt; eigenvalues (RCONDE); and computes a reciprocal condition number for
!&gt; the right and left deflating subspaces corresponding to the selected
!&gt; eigenvalues (RCONDV). The leading columns of VSL and VSR then form
!&gt; an orthonormal basis for the corresponding left and right eigenspaces
!&gt; (deflating subspaces).
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0 or for both being zero.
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
!&gt;          = 'S':  Eigenvalues are ordered (see SELCTG).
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
!&gt;          Note that a selected complex eigenvalue may no longer satisfy
!&gt;          SELCTG(ALPHAR(j),ALPHAI(j),BETA(j)) = .TRUE. after ordering,
!&gt;          since ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned), in this
!&gt;          case INFO is set to N+3.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N':  None are computed;
!&gt;          = 'E':  Computed for average of selected eigenvalues only;
!&gt;          = 'V':  Computed for selected deflating subspaces only;
!&gt;          = 'B':  Computed for both.
!&gt;          If SENSE = 'E', 'V', or 'B', SORT must equal 'S'.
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
!&gt;          be the generalized eigenvalues.  ALPHAR(j) + ALPHAI(j)*i
!&gt;          and BETA(j),j=1,...,N  are the diagonals of the complex Schur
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
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL array, dimension ( 2 )
!&gt;          If SENSE = 'E' or 'B', RCONDE(1) and RCONDE(2) contain the
!&gt;          reciprocal condition numbers for the average of the selected
!&gt;          eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL array, dimension ( 2 )
!&gt;          If SENSE = 'V' or 'B', RCONDV(1) and RCONDV(2) contain the
!&gt;          reciprocal condition numbers for the selected deflating
!&gt;          subspaces.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else if SENSE = 'E', 'V', or 'B',
!&gt;          LWORK &gt;= max( 8*N, 6*N+16, 2*SDIM*(N-SDIM) ), else
!&gt;          LWORK &gt;= max( 8*N, 6*N+16 ).
!&gt;          Note that 2*SDIM*(N-SDIM) &lt;= N*N/2.
!&gt;          Note also that an error is only returned if
!&gt;          LWORK &lt; max( 8*N, 6*N+16), but if SENSE = 'E' or 'V' or 'B'
!&gt;          this may not be large enough.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the bound on the optimal size of the WORK
!&gt;          array and the minimum size of the IWORK array, returns these
!&gt;          values as the first entries of the WORK and IWORK arrays, and
!&gt;          no error message related to LWORK or LIWORK is issued by
!&gt;          XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the minimum LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If SENSE = 'N' or N = 0, LIWORK &gt;= 1, otherwise
!&gt;          LIWORK &gt;= N+6.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the bound on the optimal size of the
!&gt;          WORK array and the minimum size of the IWORK array, returns
!&gt;          these values as the first entries of the WORK and IWORK
!&gt;          arrays, and no error message related to LWORK or LIWORK is
!&gt;          issued by XERBLA.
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
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in SHGEQZ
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  An approximate (asymptotic) bound on the average absolute error of
!&gt;  the selected eigenvalues is
!&gt;
!&gt;       EPS * norm((A, B)) / RCONDE( 1 ).
!&gt;
!&gt;  An approximate (asymptotic) bound on the maximum angular error in
!&gt;  the computed deflating subspaces is
!&gt;
!&gt;       EPS * norm((A, B)) / RCONDV( 2 ).
!&gt;
!&gt;  See LAPACK User's Guide, section 4.11 for more information.
!&gt; </pre> <h3>subroutine zggesx (character jobvsl, character jobvsr, character sort, external selctg, character sense, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer sdim, complex*16, dimension( * ) alpha, complex*16, dimension( * ) beta, complex*16, dimension( ldvsl, * ) vsl, integer ldvsl, complex*16, dimension( ldvsr, * ) vsr, integer ldvsr, double precision, dimension( 2 ) rconde, double precision, dimension( 2 ) rcondv, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer liwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> ZGGESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGESX computes for a pair of N-by-N complex nonsymmetric matrices
!&gt; (A,B), the generalized eigenvalues, the complex Schur form (S,T),
!&gt; and, optionally, the left and/or right matrices of Schur vectors (VSL
!&gt; and VSR).  This gives the generalized Schur factorization
!&gt;
!&gt;      (A,B) = ( (VSL) S (VSR)**H, (VSL) T (VSR)**H )
!&gt;
!&gt; where (VSR)**H is the conjugate-transpose of VSR.
!&gt;
!&gt; Optionally, it also orders the eigenvalues so that a selected cluster
!&gt; of eigenvalues appears in the leading diagonal blocks of the upper
!&gt; triangular matrix S and the upper triangular matrix T; computes
!&gt; a reciprocal condition number for the average of the selected
!&gt; eigenvalues (RCONDE); and computes a reciprocal condition number for
!&gt; the right and left deflating subspaces corresponding to the selected
!&gt; eigenvalues (RCONDV). The leading columns of VSL and VSR then form
!&gt; an orthonormal basis for the corresponding left and right eigenspaces
!&gt; (deflating subspaces).
!&gt;
!&gt; A generalized eigenvalue for a pair of matrices (A,B) is a scalar w
!&gt; or a ratio alpha/beta = w, such that  A - w*B is singular.  It is
!&gt; usually represented as the pair (alpha,beta), as there is a
!&gt; reasonable interpretation for beta=0 or for both being zero.
!&gt;
!&gt; A pair of matrices (S,T) is in generalized complex Schur form if T is
!&gt; upper triangular with non-negative diagonal and S is upper
!&gt; triangular.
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
!&gt;          Note that a selected complex eigenvalue may no longer satisfy
!&gt;          SELCTG(ALPHA(j),BETA(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned), in this
!&gt;          case INFO is set to N+3 see INFO below).
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for average of selected eigenvalues only;
!&gt;          = 'V': Computed for selected deflating subspaces only;
!&gt;          = 'B': Computed for both.
!&gt;          If SENSE = 'E', 'V', or 'B', SORT must equal 'S'.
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
!&gt;          On exit, ALPHA(j)/BETA(j), j=1,...,N, will be the
!&gt;          generalized eigenvalues.  ALPHA(j) and BETA(j),j=1,...,N  are
!&gt;          the diagonals of the complex Schur form (S,T).  BETA(j) will
!&gt;          be non-negative real.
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
!&gt;          The leading dimension of the matrix VSL. LDVSL &gt;=1, and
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
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION array, dimension ( 2 )
!&gt;          If SENSE = 'E' or 'B', RCONDE(1) and RCONDE(2) contain the
!&gt;          reciprocal condition numbers for the average of the selected
!&gt;          eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION array, dimension ( 2 )
!&gt;          If SENSE = 'V' or 'B', RCONDV(1) and RCONDV(2) contain the
!&gt;          reciprocal condition number for the selected deflating
!&gt;          subspaces.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else if SENSE = 'E', 'V', or 'B',
!&gt;          LWORK &gt;= MAX(1,2*N,2*SDIM*(N-SDIM)), else
!&gt;          LWORK &gt;= MAX(1,2*N).  Note that 2*SDIM*(N-SDIM) &lt;= N*N/2.
!&gt;          Note also that an error is only returned if
!&gt;          LWORK &lt; MAX(1,2*N), but if SENSE = 'E' or 'V' or 'B' this may
!&gt;          not be large enough.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the bound on the optimal size of the WORK
!&gt;          array and the minimum size of the IWORK array, returns these
!&gt;          values as the first entries of the WORK and IWORK arrays, and
!&gt;          no error message related to LWORK or LIWORK is issued by
!&gt;          XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension ( 8*N )
!&gt;          Real workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the minimum LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If SENSE = 'N' or N = 0, LIWORK &gt;= 1, otherwise
!&gt;          LIWORK &gt;= N+2.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the bound on the optimal size of the
!&gt;          WORK array and the minimum size of the IWORK array, returns
!&gt;          these values as the first entries of the WORK and IWORK
!&gt;          arrays, and no error message related to LWORK or LIWORK is
!&gt;          issued by XERBLA.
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
!&gt;                form, but ALPHA(j) and BETA(j) should be correct for
!&gt;                j=INFO+1,...,N.
!&gt;          &gt; N:  =N+1: other than QZ iteration failed in ZHGEQZ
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
