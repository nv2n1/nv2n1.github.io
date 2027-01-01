---
title: "gees(3)"
name: "gees"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gees/"
description: "gees – gees: Schur form"
---

<p>gees – gees: Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgees (jobvs, sort, select, n, a, lda, sdim, w, vs, ldvs, work, lwork, rwork, bwork, info) CGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine dgees (jobvs, sort, select, n, a, lda, sdim, wr, wi, vs, ldvs, work, lwork, bwork, info) DGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine sgees (jobvs, sort, select, n, a, lda, sdim, wr, wi, vs, ldvs, work, lwork, bwork, info) SGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine zgees (jobvs, sort, select, n, a, lda, sdim, w, vs, ldvs, work, lwork, rwork, bwork, info) ZGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgees (character jobvs, character sort, external select, integer n, complex, dimension( lda, * ) a, integer lda, integer sdim, complex, dimension( * ) w, complex, dimension( ldvs, * ) vs, integer ldvs, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> CGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEES computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues, the Schur form T, and, optionally, the matrix of Schur
!&gt; vectors Z.  This gives the Schur factorization A = Z*T*(Z**H).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; Schur form so that selected eigenvalues are at the top left.
!&gt; The leading columns of Z then form an orthonormal basis for the
!&gt; invariant subspace corresponding to the selected eigenvalues.
!&gt;
!&gt; A complex matrix is in Schur form if it is upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVS</i></p>
<pre>!&gt;          JOBVS is CHARACTER*1
!&gt;          = 'N': Schur vectors are not computed;
!&gt;          = 'V': Schur vectors are computed.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the Schur form.
!&gt;          = 'N': Eigenvalues are not ordered:
!&gt;          = 'S': Eigenvalues are ordered (see SELECT).
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is a LOGICAL FUNCTION of one COMPLEX argument
!&gt;          SELECT must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'S', SELECT is used to select eigenvalues to order
!&gt;          to the top left of the Schur form.
!&gt;          IF SORT = 'N', SELECT is not referenced.
!&gt;          The eigenvalue W(j) is selected if SELECT(W(j)) is true.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten by its Schur form T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues for which
!&gt;                         SELECT is true.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;          W contains the computed eigenvalues, in the same order that
!&gt;          they appear on the diagonal of the output Schur form T.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is COMPLEX array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the unitary matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1; if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,2*N).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          Not referenced if SORT = 'N'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;               &lt;= N:  the QR algorithm failed to compute all the
!&gt;                      eigenvalues; elements 1:ILO-1 and i+1:N of W
!&gt;                      contain those eigenvalues which have converged;
!&gt;                      if JOBVS = 'V', VS contains the matrix which
!&gt;                      reduces A to its partially converged Schur form.
!&gt;               = N+1: the eigenvalues could not be reordered because
!&gt;                      some eigenvalues were too close to separate (the
!&gt;                      problem is very ill-conditioned);
!&gt;               = N+2: after reordering, roundoff changed values of
!&gt;                      some complex eigenvalues so that leading
!&gt;                      eigenvalues in the Schur form no longer satisfy
!&gt;                      SELECT = .TRUE..  This could also be caused by
!&gt;                      underflow due to scaling.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgees (character jobvs, character sort, external select, integer n, double precision, dimension( lda, * ) a, integer lda, integer sdim, double precision, dimension( * ) wr, double precision, dimension( * ) wi, double precision, dimension( ldvs, * ) vs, integer ldvs, double precision, dimension( * ) work, integer lwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> DGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEES computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues, the real Schur form T, and, optionally, the matrix of
!&gt; Schur vectors Z.  This gives the Schur factorization A = Z*T*(Z**T).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; real Schur form so that selected eigenvalues are at the top left.
!&gt; The leading columns of Z then form an orthonormal basis for the
!&gt; invariant subspace corresponding to the selected eigenvalues.
!&gt;
!&gt; A matrix is in real Schur form if it is upper quasi-triangular with
!&gt; 1-by-1 and 2-by-2 blocks. 2-by-2 blocks will be standardized in the
!&gt; form
!&gt;         [  a  b  ]
!&gt;         [  c  a  ]
!&gt;
!&gt; where b*c &lt; 0. The eigenvalues of such a block are a +- sqrt(bc).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVS</i></p>
<pre>!&gt;          JOBVS is CHARACTER*1
!&gt;          = 'N': Schur vectors are not computed;
!&gt;          = 'V': Schur vectors are computed.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the Schur form.
!&gt;          = 'N': Eigenvalues are not ordered;
!&gt;          = 'S': Eigenvalues are ordered (see SELECT).
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is a LOGICAL FUNCTION of two DOUBLE PRECISION arguments
!&gt;          SELECT must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'S', SELECT is used to select eigenvalues to sort
!&gt;          to the top left of the Schur form.
!&gt;          If SORT = 'N', SELECT is not referenced.
!&gt;          An eigenvalue WR(j)+sqrt(-1)*WI(j) is selected if
!&gt;          SELECT(WR(j),WI(j)) is true; i.e., if either one of a complex
!&gt;          conjugate pair of eigenvalues is selected, then both complex
!&gt;          eigenvalues are selected.
!&gt;          Note that a selected complex eigenvalue may no longer
!&gt;          satisfy SELECT(WR(j),WI(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned); in this
!&gt;          case INFO is set to N+2 (see INFO below).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten by its real Schur form T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues (after sorting)
!&gt;                         for which SELECT is true. (Complex conjugate
!&gt;                         pairs for which SELECT is true for either
!&gt;                         eigenvalue count as 2.)
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (N)
!&gt;          WR and WI contain the real and imaginary parts,
!&gt;          respectively, of the computed eigenvalues in the same order
!&gt;          that they appear on the diagonal of the output Schur form T.
!&gt;          Complex conjugate pairs of eigenvalues will appear
!&gt;          consecutively with the eigenvalue having the positive
!&gt;          imaginary part first.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is DOUBLE PRECISION array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the orthogonal matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1; if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,3*N).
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;             &lt;= N: the QR algorithm failed to compute all the
!&gt;                   eigenvalues; elements 1:ILO-1 and i+1:N of WR and WI
!&gt;                   contain those eigenvalues which have converged; if
!&gt;                   JOBVS = 'V', VS contains the matrix which reduces A
!&gt;                   to its partially converged Schur form.
!&gt;             = N+1: the eigenvalues could not be reordered because some
!&gt;                   eigenvalues were too close to separate (the problem
!&gt;                   is very ill-conditioned);
!&gt;             = N+2: after reordering, roundoff changed values of some
!&gt;                   complex eigenvalues so that leading eigenvalues in
!&gt;                   the Schur form no longer satisfy SELECT=.TRUE.  This
!&gt;                   could also be caused by underflow due to scaling.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgees (character jobvs, character sort, external select, integer n, real, dimension( lda, * ) a, integer lda, integer sdim, real, dimension( * ) wr, real, dimension( * ) wi, real, dimension( ldvs, * ) vs, integer ldvs, real, dimension( * ) work, integer lwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> SGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEES computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues, the real Schur form T, and, optionally, the matrix of
!&gt; Schur vectors Z.  This gives the Schur factorization A = Z*T*(Z**T).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; real Schur form so that selected eigenvalues are at the top left.
!&gt; The leading columns of Z then form an orthonormal basis for the
!&gt; invariant subspace corresponding to the selected eigenvalues.
!&gt;
!&gt; A matrix is in real Schur form if it is upper quasi-triangular with
!&gt; 1-by-1 and 2-by-2 blocks. 2-by-2 blocks will be standardized in the
!&gt; form
!&gt;         [  a  b  ]
!&gt;         [  c  a  ]
!&gt;
!&gt; where b*c &lt; 0. The eigenvalues of such a block are a +- sqrt(bc).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVS</i></p>
<pre>!&gt;          JOBVS is CHARACTER*1
!&gt;          = 'N': Schur vectors are not computed;
!&gt;          = 'V': Schur vectors are computed.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the Schur form.
!&gt;          = 'N': Eigenvalues are not ordered;
!&gt;          = 'S': Eigenvalues are ordered (see SELECT).
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is a LOGICAL FUNCTION of two REAL arguments
!&gt;          SELECT must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'S', SELECT is used to select eigenvalues to sort
!&gt;          to the top left of the Schur form.
!&gt;          If SORT = 'N', SELECT is not referenced.
!&gt;          An eigenvalue WR(j)+sqrt(-1)*WI(j) is selected if
!&gt;          SELECT(WR(j),WI(j)) is true; i.e., if either one of a complex
!&gt;          conjugate pair of eigenvalues is selected, then both complex
!&gt;          eigenvalues are selected.
!&gt;          Note that a selected complex eigenvalue may no longer
!&gt;          satisfy SELECT(WR(j),WI(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned); in this
!&gt;          case INFO is set to N+2 (see INFO below).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten by its real Schur form T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues (after sorting)
!&gt;                         for which SELECT is true. (Complex conjugate
!&gt;                         pairs for which SELECT is true for either
!&gt;                         eigenvalue count as 2.)
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (N)
!&gt;          WR and WI contain the real and imaginary parts,
!&gt;          respectively, of the computed eigenvalues in the same order
!&gt;          that they appear on the diagonal of the output Schur form T.
!&gt;          Complex conjugate pairs of eigenvalues will appear
!&gt;          consecutively with the eigenvalue having the positive
!&gt;          imaginary part first.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is REAL array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the orthogonal matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1; if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,3*N).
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;             &lt;= N: the QR algorithm failed to compute all the
!&gt;                   eigenvalues; elements 1:ILO-1 and i+1:N of WR and WI
!&gt;                   contain those eigenvalues which have converged; if
!&gt;                   JOBVS = 'V', VS contains the matrix which reduces A
!&gt;                   to its partially converged Schur form.
!&gt;             = N+1: the eigenvalues could not be reordered because some
!&gt;                   eigenvalues were too close to separate (the problem
!&gt;                   is very ill-conditioned);
!&gt;             = N+2: after reordering, roundoff changed values of some
!&gt;                   complex eigenvalues so that leading eigenvalues in
!&gt;                   the Schur form no longer satisfy SELECT=.TRUE.  This
!&gt;                   could also be caused by underflow due to scaling.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgees (character jobvs, character sort, external select, integer n, complex*16, dimension( lda, * ) a, integer lda, integer sdim, complex*16, dimension( * ) w, complex*16, dimension( ldvs, * ) vs, integer ldvs, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> ZGEES computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEES computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues, the Schur form T, and, optionally, the matrix of Schur
!&gt; vectors Z.  This gives the Schur factorization A = Z*T*(Z**H).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; Schur form so that selected eigenvalues are at the top left.
!&gt; The leading columns of Z then form an orthonormal basis for the
!&gt; invariant subspace corresponding to the selected eigenvalues.
!&gt;
!&gt; A complex matrix is in Schur form if it is upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVS</i></p>
<pre>!&gt;          JOBVS is CHARACTER*1
!&gt;          = 'N': Schur vectors are not computed;
!&gt;          = 'V': Schur vectors are computed.
!&gt; </pre>
<p><i>SORT</i></p>

<pre>!&gt;          SORT is CHARACTER*1
!&gt;          Specifies whether or not to order the eigenvalues on the
!&gt;          diagonal of the Schur form.
!&gt;          = 'N': Eigenvalues are not ordered:
!&gt;          = 'S': Eigenvalues are ordered (see SELECT).
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is a LOGICAL FUNCTION of one COMPLEX*16 argument
!&gt;          SELECT must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'S', SELECT is used to select eigenvalues to order
!&gt;          to the top left of the Schur form.
!&gt;          IF SORT = 'N', SELECT is not referenced.
!&gt;          The eigenvalue W(j) is selected if SELECT(W(j)) is true.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten by its Schur form T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>SDIM</i></p>

<pre>!&gt;          SDIM is INTEGER
!&gt;          If SORT = 'N', SDIM = 0.
!&gt;          If SORT = 'S', SDIM = number of eigenvalues for which
!&gt;                         SELECT is true.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;          W contains the computed eigenvalues, in the same order that
!&gt;          they appear on the diagonal of the output Schur form T.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is COMPLEX*16 array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the unitary matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1; if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,2*N).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>BWORK</i></p>

<pre>!&gt;          BWORK is LOGICAL array, dimension (N)
!&gt;          Not referenced if SORT = 'N'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;               &lt;= N:  the QR algorithm failed to compute all the
!&gt;                      eigenvalues; elements 1:ILO-1 and i+1:N of W
!&gt;                      contain those eigenvalues which have converged;
!&gt;                      if JOBVS = 'V', VS contains the matrix which
!&gt;                      reduces A to its partially converged Schur form.
!&gt;               = N+1: the eigenvalues could not be reordered because
!&gt;                      some eigenvalues were too close to separate (the
!&gt;                      problem is very ill-conditioned);
!&gt;               = N+2: after reordering, roundoff changed values of
!&gt;                      some complex eigenvalues so that leading
!&gt;                      eigenvalues in the Schur form no longer satisfy
!&gt;                      SELECT = .TRUE..  This could also be caused by
!&gt;                      underflow due to scaling.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
