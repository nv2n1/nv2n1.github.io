---
title: "geesx(3)"
name: "geesx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geesx/"
description: "geesx – geesx: Schur form, expert"
---

<p>geesx – geesx: Schur form, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeesx (jobvs, sort, select, sense, n, a, lda, sdim, w, vs, ldvs, rconde, rcondv, work, lwork, rwork, bwork, info) CGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine dgeesx (jobvs, sort, select, sense, n, a, lda, sdim, wr, wi, vs, ldvs, rconde, rcondv, work, lwork, iwork, liwork, bwork, info) DGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine sgeesx (jobvs, sort, select, sense, n, a, lda, sdim, wr, wi, vs, ldvs, rconde, rcondv, work, lwork, iwork, liwork, bwork, info) SGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices subroutine zgeesx (jobvs, sort, select, sense, n, a, lda, sdim, w, vs, ldvs, rconde, rcondv, work, lwork, rwork, bwork, info) ZGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgeesx (character jobvs, character sort, external select, character sense, integer n, complex, dimension( lda, * ) a, integer lda, integer sdim, complex, dimension( * ) w, complex, dimension( ldvs, * ) vs, integer ldvs, real rconde, real rcondv, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> CGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEESX computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues, the Schur form T, and, optionally, the matrix of Schur
!&gt; vectors Z.  This gives the Schur factorization A = Z*T*(Z**H).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; Schur form so that selected eigenvalues are at the top left;
!&gt; computes a reciprocal condition number for the average of the
!&gt; selected eigenvalues (RCONDE); and computes a reciprocal condition
!&gt; number for the right invariant subspace corresponding to the
!&gt; selected eigenvalues (RCONDV).  The leading columns of Z form an
!&gt; orthonormal basis for this invariant subspace.
!&gt;
!&gt; For further explanation of the reciprocal condition numbers RCONDE
!&gt; and RCONDV, see Section 4.10 of the LAPACK Users' Guide (where
!&gt; these quantities are called s and sep respectively).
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
!&gt;          = 'N': Eigenvalues are not ordered;
!&gt;          = 'S': Eigenvalues are ordered (see SELECT).
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is a LOGICAL FUNCTION of one COMPLEX argument
!&gt;          SELECT must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'S', SELECT is used to select eigenvalues to order
!&gt;          to the top left of the Schur form.
!&gt;          If SORT = 'N', SELECT is not referenced.
!&gt;          An eigenvalue W(j) is selected if SELECT(W(j)) is true.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for average of selected eigenvalues only;
!&gt;          = 'V': Computed for selected right invariant subspace only;
!&gt;          = 'B': Computed for both.
!&gt;          If SENSE = 'E', 'V' or 'B', SORT must equal 'S'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A is overwritten by its Schur form T.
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
!&gt;          W contains the computed eigenvalues, in the same order
!&gt;          that they appear on the diagonal of the output Schur form T.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is COMPLEX array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the unitary matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1, and if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL
!&gt;          If SENSE = 'E' or 'B', RCONDE contains the reciprocal
!&gt;          condition number for the average of the selected eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL
!&gt;          If SENSE = 'V' or 'B', RCONDV contains the reciprocal
!&gt;          condition number for the selected right invariant subspace.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,2*N).
!&gt;          Also, if SENSE = 'E' or 'V' or 'B', LWORK &gt;= 2*SDIM*(N-SDIM),
!&gt;          where SDIM is the number of selected eigenvalues computed by
!&gt;          this routine.  Note that 2*SDIM*(N-SDIM) &lt;= N*N/2. Note also
!&gt;          that an error is only returned if LWORK &lt; max(1,2*N), but if
!&gt;          SENSE = 'E' or 'V' or 'B' this may not be large enough.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates upper bound on the optimal size of the
!&gt;          array WORK, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued by
!&gt;          XERBLA.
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
!&gt;             &lt;= N: the QR algorithm failed to compute all the
!&gt;                   eigenvalues; elements 1:ILO-1 and i+1:N of W
!&gt;                   contain those eigenvalues which have converged; if
!&gt;                   JOBVS = 'V', VS contains the transformation which
!&gt;                   reduces A to its partially converged Schur form.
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

<p>NAG Ltd.</p> <h3>subroutine dgeesx (character jobvs, character sort, external select, character sense, integer n, double precision, dimension( lda, * ) a, integer lda, integer sdim, double precision, dimension( * ) wr, double precision, dimension( * ) wi, double precision, dimension( ldvs, * ) vs, integer ldvs, double precision rconde, double precision rcondv, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> DGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEESX computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues, the real Schur form T, and, optionally, the matrix of
!&gt; Schur vectors Z.  This gives the Schur factorization A = Z*T*(Z**T).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; real Schur form so that selected eigenvalues are at the top left;
!&gt; computes a reciprocal condition number for the average of the
!&gt; selected eigenvalues (RCONDE); and computes a reciprocal condition
!&gt; number for the right invariant subspace corresponding to the
!&gt; selected eigenvalues (RCONDV).  The leading columns of Z form an
!&gt; orthonormal basis for this invariant subspace.
!&gt;
!&gt; For further explanation of the reciprocal condition numbers RCONDE
!&gt; and RCONDV, see Section 4.10 of the LAPACK Users' Guide (where
!&gt; these quantities are called s and sep respectively).
!&gt;
!&gt; A real matrix is in real Schur form if it is upper quasi-triangular
!&gt; with 1-by-1 and 2-by-2 blocks. 2-by-2 blocks will be standardized in
!&gt; the form
!&gt;           [  a  b  ]
!&gt;           [  c  a  ]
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
!&gt;          SELECT(WR(j),WI(j)) is true; i.e., if either one of a
!&gt;          complex conjugate pair of eigenvalues is selected, then both
!&gt;          are.  Note that a selected complex eigenvalue may no longer
!&gt;          satisfy SELECT(WR(j),WI(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned); in this
!&gt;          case INFO may be set to N+3 (see INFO below).
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for average of selected eigenvalues only;
!&gt;          = 'V': Computed for selected right invariant subspace only;
!&gt;          = 'B': Computed for both.
!&gt;          If SENSE = 'E', 'V' or 'B', SORT must equal 'S'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A is overwritten by its real Schur form T.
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
!&gt;          WR and WI contain the real and imaginary parts, respectively,
!&gt;          of the computed eigenvalues, in the same order that they
!&gt;          appear on the diagonal of the output Schur form T.  Complex
!&gt;          conjugate pairs of eigenvalues appear consecutively with the
!&gt;          eigenvalue having the positive imaginary part first.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is DOUBLE PRECISION array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the orthogonal matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1, and if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION
!&gt;          If SENSE = 'E' or 'B', RCONDE contains the reciprocal
!&gt;          condition number for the average of the selected eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION
!&gt;          If SENSE = 'V' or 'B', RCONDV contains the reciprocal
!&gt;          condition number for the selected right invariant subspace.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,3*N).
!&gt;          Also, if SENSE = 'E' or 'V' or 'B',
!&gt;          LWORK &gt;= N+2*SDIM*(N-SDIM), where SDIM is the number of
!&gt;          selected eigenvalues computed by this routine.  Note that
!&gt;          N+2*SDIM*(N-SDIM) &lt;= N+N*N/2. Note also that an error is only
!&gt;          returned if LWORK &lt; max(1,3*N), but if SENSE = 'E' or 'V' or
!&gt;          'B' this may not be large enough.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates upper bounds on the optimal sizes of the
!&gt;          arrays WORK and IWORK, returns these values as the first
!&gt;          entries of the WORK and IWORK arrays, and no error messages
!&gt;          related to LWORK or LIWORK are issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          LIWORK &gt;= 1; if SENSE = 'V' or 'B', LIWORK &gt;= SDIM*(N-SDIM).
!&gt;          Note that SDIM*(N-SDIM) &lt;= N*N/4. Note also that an error is
!&gt;          only returned if LIWORK &lt; 1, but if SENSE = 'V' or 'B' this
!&gt;          may not be large enough.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates upper bounds on the optimal sizes of
!&gt;          the arrays WORK and IWORK, returns these values as the first
!&gt;          entries of the WORK and IWORK arrays, and no error messages
!&gt;          related to LWORK or LIWORK are issued by XERBLA.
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
!&gt;                   JOBVS = 'V', VS contains the transformation which
!&gt;                   reduces A to its partially converged Schur form.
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

<p>NAG Ltd.</p> <h3>subroutine sgeesx (character jobvs, character sort, external select, character sense, integer n, real, dimension( lda, * ) a, integer lda, integer sdim, real, dimension( * ) wr, real, dimension( * ) wi, real, dimension( ldvs, * ) vs, integer ldvs, real rconde, real rcondv, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> SGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEESX computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues, the real Schur form T, and, optionally, the matrix of
!&gt; Schur vectors Z.  This gives the Schur factorization A = Z*T*(Z**T).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; real Schur form so that selected eigenvalues are at the top left;
!&gt; computes a reciprocal condition number for the average of the
!&gt; selected eigenvalues (RCONDE); and computes a reciprocal condition
!&gt; number for the right invariant subspace corresponding to the
!&gt; selected eigenvalues (RCONDV).  The leading columns of Z form an
!&gt; orthonormal basis for this invariant subspace.
!&gt;
!&gt; For further explanation of the reciprocal condition numbers RCONDE
!&gt; and RCONDV, see Section 4.10 of the LAPACK Users' Guide (where
!&gt; these quantities are called s and sep respectively).
!&gt;
!&gt; A real matrix is in real Schur form if it is upper quasi-triangular
!&gt; with 1-by-1 and 2-by-2 blocks. 2-by-2 blocks will be standardized in
!&gt; the form
!&gt;           [  a  b  ]
!&gt;           [  c  a  ]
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
!&gt;          SELECT(WR(j),WI(j)) is true; i.e., if either one of a
!&gt;          complex conjugate pair of eigenvalues is selected, then both
!&gt;          are.  Note that a selected complex eigenvalue may no longer
!&gt;          satisfy SELECT(WR(j),WI(j)) = .TRUE. after ordering, since
!&gt;          ordering may change the value of complex eigenvalues
!&gt;          (especially if the eigenvalue is ill-conditioned); in this
!&gt;          case INFO may be set to N+3 (see INFO below).
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for average of selected eigenvalues only;
!&gt;          = 'V': Computed for selected right invariant subspace only;
!&gt;          = 'B': Computed for both.
!&gt;          If SENSE = 'E', 'V' or 'B', SORT must equal 'S'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A is overwritten by its real Schur form T.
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
!&gt;          WR and WI contain the real and imaginary parts, respectively,
!&gt;          of the computed eigenvalues, in the same order that they
!&gt;          appear on the diagonal of the output Schur form T.  Complex
!&gt;          conjugate pairs of eigenvalues appear consecutively with the
!&gt;          eigenvalue having the positive imaginary part first.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is REAL array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the orthogonal matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1, and if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL
!&gt;          If SENSE = 'E' or 'B', RCONDE contains the reciprocal
!&gt;          condition number for the average of the selected eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL
!&gt;          If SENSE = 'V' or 'B', RCONDV contains the reciprocal
!&gt;          condition number for the selected right invariant subspace.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,3*N).
!&gt;          Also, if SENSE = 'E' or 'V' or 'B',
!&gt;          LWORK &gt;= N+2*SDIM*(N-SDIM), where SDIM is the number of
!&gt;          selected eigenvalues computed by this routine.  Note that
!&gt;          N+2*SDIM*(N-SDIM) &lt;= N+N*N/2. Note also that an error is only
!&gt;          returned if LWORK &lt; max(1,3*N), but if SENSE = 'E' or 'V' or
!&gt;          'B' this may not be large enough.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates upper bounds on the optimal sizes of the
!&gt;          arrays WORK and IWORK, returns these values as the first
!&gt;          entries of the WORK and IWORK arrays, and no error messages
!&gt;          related to LWORK or LIWORK are issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          LIWORK &gt;= 1; if SENSE = 'V' or 'B', LIWORK &gt;= SDIM*(N-SDIM).
!&gt;          Note that SDIM*(N-SDIM) &lt;= N*N/4. Note also that an error is
!&gt;          only returned if LIWORK &lt; 1, but if SENSE = 'V' or 'B' this
!&gt;          may not be large enough.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates upper bounds on the optimal sizes of
!&gt;          the arrays WORK and IWORK, returns these values as the first
!&gt;          entries of the WORK and IWORK arrays, and no error messages
!&gt;          related to LWORK or LIWORK are issued by XERBLA.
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
!&gt;                   JOBVS = 'V', VS contains the transformation which
!&gt;                   reduces A to its partially converged Schur form.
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

<p>NAG Ltd.</p> <h3>subroutine zgeesx (character jobvs, character sort, external select, character sense, integer n, complex*16, dimension( lda, * ) a, integer lda, integer sdim, complex*16, dimension( * ) w, complex*16, dimension( ldvs, * ) vs, integer ldvs, double precision rconde, double precision rcondv, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, logical, dimension( * ) bwork, integer info)</h3>
<p><b> ZGEESX computes the eigenvalues, the Schur form, and, optionally, the matrix of Schur vectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEESX computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues, the Schur form T, and, optionally, the matrix of Schur
!&gt; vectors Z.  This gives the Schur factorization A = Z*T*(Z**H).
!&gt;
!&gt; Optionally, it also orders the eigenvalues on the diagonal of the
!&gt; Schur form so that selected eigenvalues are at the top left;
!&gt; computes a reciprocal condition number for the average of the
!&gt; selected eigenvalues (RCONDE); and computes a reciprocal condition
!&gt; number for the right invariant subspace corresponding to the
!&gt; selected eigenvalues (RCONDV).  The leading columns of Z form an
!&gt; orthonormal basis for this invariant subspace.
!&gt;
!&gt; For further explanation of the reciprocal condition numbers RCONDE
!&gt; and RCONDV, see Section 4.10 of the LAPACK Users' Guide (where
!&gt; these quantities are called s and sep respectively).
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
!&gt;          = 'N': Eigenvalues are not ordered;
!&gt;          = 'S': Eigenvalues are ordered (see SELECT).
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is a LOGICAL FUNCTION of one COMPLEX*16 argument
!&gt;          SELECT must be declared EXTERNAL in the calling subroutine.
!&gt;          If SORT = 'S', SELECT is used to select eigenvalues to order
!&gt;          to the top left of the Schur form.
!&gt;          If SORT = 'N', SELECT is not referenced.
!&gt;          An eigenvalue W(j) is selected if SELECT(W(j)) is true.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for average of selected eigenvalues only;
!&gt;          = 'V': Computed for selected right invariant subspace only;
!&gt;          = 'B': Computed for both.
!&gt;          If SENSE = 'E', 'V' or 'B', SORT must equal 'S'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A is overwritten by its Schur form T.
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
!&gt;          W contains the computed eigenvalues, in the same order
!&gt;          that they appear on the diagonal of the output Schur form T.
!&gt; </pre>
<p><i>VS</i></p>

<pre>!&gt;          VS is COMPLEX*16 array, dimension (LDVS,N)
!&gt;          If JOBVS = 'V', VS contains the unitary matrix Z of Schur
!&gt;          vectors.
!&gt;          If JOBVS = 'N', VS is not referenced.
!&gt; </pre>
<p><i>LDVS</i></p>

<pre>!&gt;          LDVS is INTEGER
!&gt;          The leading dimension of the array VS.  LDVS &gt;= 1, and if
!&gt;          JOBVS = 'V', LDVS &gt;= N.
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION
!&gt;          If SENSE = 'E' or 'B', RCONDE contains the reciprocal
!&gt;          condition number for the average of the selected eigenvalues.
!&gt;          Not referenced if SENSE = 'N' or 'V'.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION
!&gt;          If SENSE = 'V' or 'B', RCONDV contains the reciprocal
!&gt;          condition number for the selected right invariant subspace.
!&gt;          Not referenced if SENSE = 'N' or 'E'.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,2*N).
!&gt;          Also, if SENSE = 'E' or 'V' or 'B', LWORK &gt;= 2*SDIM*(N-SDIM),
!&gt;          where SDIM is the number of selected eigenvalues computed by
!&gt;          this routine.  Note that 2*SDIM*(N-SDIM) &lt;= N*N/2. Note also
!&gt;          that an error is only returned if LWORK &lt; max(1,2*N), but if
!&gt;          SENSE = 'E' or 'V' or 'B' this may not be large enough.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates upper bound on the optimal size of the
!&gt;          array WORK, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued by
!&gt;          XERBLA.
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
!&gt;             &lt;= N: the QR algorithm failed to compute all the
!&gt;                   eigenvalues; elements 1:ILO-1 and i+1:N of W
!&gt;                   contain those eigenvalues which have converged; if
!&gt;                   JOBVS = 'V', VS contains the transformation which
!&gt;                   reduces A to its partially converged Schur form.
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
