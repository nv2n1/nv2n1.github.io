---
title: "geevx(3)"
name: "geevx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geevx/"
description: "geevx – geevx: eig, expert"
---

<p>geevx – geevx: eig, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeevx (balanc, jobvl, jobvr, sense, n, a, lda, w, vl, ldvl, vr, ldvr, ilo, ihi, scale, abnrm, rconde, rcondv, work, lwork, rwork, info) CGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine dgeevx (balanc, jobvl, jobvr, sense, n, a, lda, wr, wi, vl, ldvl, vr, ldvr, ilo, ihi, scale, abnrm, rconde, rcondv, work, lwork, iwork, info) DGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine sgeevx (balanc, jobvl, jobvr, sense, n, a, lda, wr, wi, vl, ldvl, vr, ldvr, ilo, ihi, scale, abnrm, rconde, rcondv, work, lwork, iwork, info) SGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine zgeevx (balanc, jobvl, jobvr, sense, n, a, lda, w, vl, ldvl, vr, ldvr, ilo, ihi, scale, abnrm, rconde, rcondv, work, lwork, rwork, info) ZGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgeevx (character balanc, character jobvl, character jobvr, character sense, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) w, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, real, dimension( * ) scale, real abnrm, real, dimension( * ) rconde, real, dimension( * ) rcondv, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEEVX computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; Optionally also, it computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; SCALE, and ABNRM), reciprocal condition numbers for the eigenvalues
!&gt; (RCONDE), and reciprocal condition numbers for the right
!&gt; eigenvectors (RCONDV).
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt;
!&gt; Balancing a matrix means permuting the rows and columns to make it
!&gt; more nearly upper triangular, and applying a diagonal similarity
!&gt; transformation D * A * D**(-1), where D is a diagonal matrix, to
!&gt; make its rows and columns closer in norm and the condition numbers
!&gt; of its eigenvalues and eigenvectors smaller.  The computed
!&gt; reciprocal condition numbers correspond to the balanced matrix.
!&gt; Permuting rows and columns will not change the condition numbers
!&gt; (in exact arithmetic) but diagonal scaling will.  For further
!&gt; explanation of balancing, see section 4.10.2 of the LAPACK
!&gt; Users' Guide.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Indicates how the input matrix should be diagonally scaled
!&gt;          and/or permuted to improve the conditioning of its
!&gt;          eigenvalues.
!&gt;          = 'N': Do not diagonally scale or permute;
!&gt;          = 'P': Perform permutations to make the matrix more nearly
!&gt;                 upper triangular. Do not diagonally scale;
!&gt;          = 'S': Diagonally scale the matrix, ie. replace A by
!&gt;                 D*A*D**(-1), where D is a diagonal matrix chosen
!&gt;                 to make the rows and columns of A more equal in
!&gt;                 norm. Do not permute;
!&gt;          = 'B': Both diagonally scale and permute A.
!&gt;
!&gt;          Computed reciprocal condition numbers will be for the matrix
!&gt;          after balancing and/or permuting. Permuting does not change
!&gt;          condition numbers (in exact arithmetic), but balancing does.
!&gt; </pre>
<p><i>JOBVL</i></p>

<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVL must = 'V'.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVR must = 'V'.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for eigenvalues only;
!&gt;          = 'V': Computed for right eigenvectors only;
!&gt;          = 'B': Computed for eigenvalues and right eigenvectors.
!&gt;
!&gt;          If SENSE = 'E' or 'B', both left and right eigenvectors
!&gt;          must also be computed (JOBVL = 'V' and JOBVR = 'V').
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.  If JOBVL = 'V' or
!&gt;          JOBVR = 'V', A contains the Schur form of the balanced
!&gt;          version of the matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;          W contains the computed eigenvalues.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          u(j) = VL(:,j), the j-th column of VL.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          v(j) = VR(:,j), the j-th column of VR.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1; if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values determined when A was
!&gt;          balanced.  The balanced A(i,j) = 0 if I &gt; J and
!&gt;          J = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          when balancing A.  If P(j) is the index of the row and column
!&gt;          interchanged with row and column j, and D(j) is the scaling
!&gt;          factor applied to row and column j, then
!&gt;          SCALE(J) = P(J),    for J = 1,...,ILO-1
!&gt;                   = D(J),    for J = ILO,...,IHI
!&gt;                   = P(J)     for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is REAL
!&gt;          The one-norm of the balanced matrix (the maximum
!&gt;          of the sum of absolute values of elements of any column).
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL array, dimension (N)
!&gt;          RCONDE(j) is the reciprocal condition number of the j-th
!&gt;          eigenvalue.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL array, dimension (N)
!&gt;          RCONDV(j) is the reciprocal condition number of the j-th
!&gt;          right eigenvector.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  If SENSE = 'N' or 'E',
!&gt;          LWORK &gt;= max(1,2*N), and if SENSE = 'V' or 'B',
!&gt;          LWORK &gt;= N*N+2*N.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors or condition numbers
!&gt;                have been computed; elements 1:ILO-1 and i+1:N of W
!&gt;                contain eigenvalues which have converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgeevx (character balanc, character jobvl, character jobvr, character sense, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) wr, double precision, dimension( * ) wi, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, double precision, dimension( * ) scale, double precision abnrm, double precision, dimension( * ) rconde, double precision, dimension( * ) rcondv, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEEVX computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; Optionally also, it computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; SCALE, and ABNRM), reciprocal condition numbers for the eigenvalues
!&gt; (RCONDE), and reciprocal condition numbers for the right
!&gt; eigenvectors (RCONDV).
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate-transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt;
!&gt; Balancing a matrix means permuting the rows and columns to make it
!&gt; more nearly upper triangular, and applying a diagonal similarity
!&gt; transformation D * A * D**(-1), where D is a diagonal matrix, to
!&gt; make its rows and columns closer in norm and the condition numbers
!&gt; of its eigenvalues and eigenvectors smaller.  The computed
!&gt; reciprocal condition numbers correspond to the balanced matrix.
!&gt; Permuting rows and columns will not change the condition numbers
!&gt; (in exact arithmetic) but diagonal scaling will.  For further
!&gt; explanation of balancing, see section 4.10.2 of the LAPACK
!&gt; Users' Guide.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Indicates how the input matrix should be diagonally scaled
!&gt;          and/or permuted to improve the conditioning of its
!&gt;          eigenvalues.
!&gt;          = 'N': Do not diagonally scale or permute;
!&gt;          = 'P': Perform permutations to make the matrix more nearly
!&gt;                 upper triangular. Do not diagonally scale;
!&gt;          = 'S': Diagonally scale the matrix, i.e. replace A by
!&gt;                 D*A*D**(-1), where D is a diagonal matrix chosen
!&gt;                 to make the rows and columns of A more equal in
!&gt;                 norm. Do not permute;
!&gt;          = 'B': Both diagonally scale and permute A.
!&gt;
!&gt;          Computed reciprocal condition numbers will be for the matrix
!&gt;          after balancing and/or permuting. Permuting does not change
!&gt;          condition numbers (in exact arithmetic), but balancing does.
!&gt; </pre>
<p><i>JOBVL</i></p>

<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVL must = 'V'.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVR must = 'V'.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for eigenvalues only;
!&gt;          = 'V': Computed for right eigenvectors only;
!&gt;          = 'B': Computed for eigenvalues and right eigenvectors.
!&gt;
!&gt;          If SENSE = 'E' or 'B', both left and right eigenvectors
!&gt;          must also be computed (JOBVL = 'V' and JOBVR = 'V').
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.  If JOBVL = 'V' or
!&gt;          JOBVR = 'V', A contains the real Schur form of the balanced
!&gt;          version of the input matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (N)
!&gt;          WR and WI contain the real and imaginary parts,
!&gt;          respectively, of the computed eigenvalues.  Complex
!&gt;          conjugate pairs of eigenvalues will appear consecutively
!&gt;          with the eigenvalue having the positive imaginary part
!&gt;          first.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          If the j-th eigenvalue is real, then u(j) = VL(:,j),
!&gt;          the j-th column of VL.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then u(j) = VL(:,j) + i*VL(:,j+1) and
!&gt;          u(j+1) = VL(:,j) - i*VL(:,j+1).
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          If the j-th eigenvalue is real, then v(j) = VR(:,j),
!&gt;          the j-th column of VR.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then v(j) = VR(:,j) + i*VR(:,j+1) and
!&gt;          v(j+1) = VR(:,j) - i*VR(:,j+1).
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1, and if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values determined when A was
!&gt;          balanced.  The balanced A(i,j) = 0 if I &gt; J and
!&gt;          J = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          when balancing A.  If P(j) is the index of the row and column
!&gt;          interchanged with row and column j, and D(j) is the scaling
!&gt;          factor applied to row and column j, then
!&gt;          SCALE(J) = P(J),    for J = 1,...,ILO-1
!&gt;                   = D(J),    for J = ILO,...,IHI
!&gt;                   = P(J)     for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is DOUBLE PRECISION
!&gt;          The one-norm of the balanced matrix (the maximum
!&gt;          of the sum of absolute values of elements of any column).
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION array, dimension (N)
!&gt;          RCONDE(j) is the reciprocal condition number of the j-th
!&gt;          eigenvalue.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION array, dimension (N)
!&gt;          RCONDV(j) is the reciprocal condition number of the j-th
!&gt;          right eigenvector.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.   If SENSE = 'N' or 'E',
!&gt;          LWORK &gt;= max(1,2*N), and if JOBVL = 'V' or JOBVR = 'V',
!&gt;          LWORK &gt;= 3*N.  If SENSE = 'V' or 'B', LWORK &gt;= N*(N+6).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (2*N-2)
!&gt;          If SENSE = 'N' or 'E', not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors or condition numbers
!&gt;                have been computed; elements 1:ILO-1 and i+1:N of WR
!&gt;                and WI contain eigenvalues which have converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgeevx (character balanc, character jobvl, character jobvr, character sense, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) wr, real, dimension( * ) wi, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, real, dimension( * ) scale, real abnrm, real, dimension( * ) rconde, real, dimension( * ) rcondv, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEEVX computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; Optionally also, it computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; SCALE, and ABNRM), reciprocal condition numbers for the eigenvalues
!&gt; (RCONDE), and reciprocal condition numbers for the right
!&gt; eigenvectors (RCONDV).
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate-transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt;
!&gt; Balancing a matrix means permuting the rows and columns to make it
!&gt; more nearly upper triangular, and applying a diagonal similarity
!&gt; transformation D * A * D**(-1), where D is a diagonal matrix, to
!&gt; make its rows and columns closer in norm and the condition numbers
!&gt; of its eigenvalues and eigenvectors smaller.  The computed
!&gt; reciprocal condition numbers correspond to the balanced matrix.
!&gt; Permuting rows and columns will not change the condition numbers
!&gt; (in exact arithmetic) but diagonal scaling will.  For further
!&gt; explanation of balancing, see section 4.10.2 of the LAPACK
!&gt; Users' Guide.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Indicates how the input matrix should be diagonally scaled
!&gt;          and/or permuted to improve the conditioning of its
!&gt;          eigenvalues.
!&gt;          = 'N': Do not diagonally scale or permute;
!&gt;          = 'P': Perform permutations to make the matrix more nearly
!&gt;                 upper triangular. Do not diagonally scale;
!&gt;          = 'S': Diagonally scale the matrix, i.e. replace A by
!&gt;                 D*A*D**(-1), where D is a diagonal matrix chosen
!&gt;                 to make the rows and columns of A more equal in
!&gt;                 norm. Do not permute;
!&gt;          = 'B': Both diagonally scale and permute A.
!&gt;
!&gt;          Computed reciprocal condition numbers will be for the matrix
!&gt;          after balancing and/or permuting. Permuting does not change
!&gt;          condition numbers (in exact arithmetic), but balancing does.
!&gt; </pre>
<p><i>JOBVL</i></p>

<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVL must = 'V'.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVR must = 'V'.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for eigenvalues only;
!&gt;          = 'V': Computed for right eigenvectors only;
!&gt;          = 'B': Computed for eigenvalues and right eigenvectors.
!&gt;
!&gt;          If SENSE = 'E' or 'B', both left and right eigenvectors
!&gt;          must also be computed (JOBVL = 'V' and JOBVR = 'V').
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.  If JOBVL = 'V' or
!&gt;          JOBVR = 'V', A contains the real Schur form of the balanced
!&gt;          version of the input matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (N)
!&gt;          WR and WI contain the real and imaginary parts,
!&gt;          respectively, of the computed eigenvalues.  Complex
!&gt;          conjugate pairs of eigenvalues will appear consecutively
!&gt;          with the eigenvalue having the positive imaginary part
!&gt;          first.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          If the j-th eigenvalue is real, then u(j) = VL(:,j),
!&gt;          the j-th column of VL.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then u(j) = VL(:,j) + i*VL(:,j+1) and
!&gt;          u(j+1) = VL(:,j) - i*VL(:,j+1).
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          If the j-th eigenvalue is real, then v(j) = VR(:,j),
!&gt;          the j-th column of VR.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then v(j) = VR(:,j) + i*VR(:,j+1) and
!&gt;          v(j+1) = VR(:,j) - i*VR(:,j+1).
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1, and if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values determined when A was
!&gt;          balanced.  The balanced A(i,j) = 0 if I &gt; J and
!&gt;          J = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          when balancing A.  If P(j) is the index of the row and column
!&gt;          interchanged with row and column j, and D(j) is the scaling
!&gt;          factor applied to row and column j, then
!&gt;          SCALE(J) = P(J),    for J = 1,...,ILO-1
!&gt;                   = D(J),    for J = ILO,...,IHI
!&gt;                   = P(J)     for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is REAL
!&gt;          The one-norm of the balanced matrix (the maximum
!&gt;          of the sum of absolute values of elements of any column).
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is REAL array, dimension (N)
!&gt;          RCONDE(j) is the reciprocal condition number of the j-th
!&gt;          eigenvalue.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is REAL array, dimension (N)
!&gt;          RCONDV(j) is the reciprocal condition number of the j-th
!&gt;          right eigenvector.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.   If SENSE = 'N' or 'E',
!&gt;          LWORK &gt;= max(1,2*N), and if JOBVL = 'V' or JOBVR = 'V',
!&gt;          LWORK &gt;= 3*N.  If SENSE = 'V' or 'B', LWORK &gt;= N*(N+6).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (2*N-2)
!&gt;          If SENSE = 'N' or 'E', not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors or condition numbers
!&gt;                have been computed; elements 1:ILO-1 and i+1:N of WR
!&gt;                and WI contain eigenvalues which have converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgeevx (character balanc, character jobvl, character jobvr, character sense, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) w, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, integer ilo, integer ihi, double precision, dimension( * ) scale, double precision abnrm, double precision, dimension( * ) rconde, double precision, dimension( * ) rcondv, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGEEVX computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEEVX computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; Optionally also, it computes a balancing transformation to improve
!&gt; the conditioning of the eigenvalues and eigenvectors (ILO, IHI,
!&gt; SCALE, and ABNRM), reciprocal condition numbers for the eigenvalues
!&gt; (RCONDE), and reciprocal condition numbers for the right
!&gt; eigenvectors (RCONDV).
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt;
!&gt; Balancing a matrix means permuting the rows and columns to make it
!&gt; more nearly upper triangular, and applying a diagonal similarity
!&gt; transformation D * A * D**(-1), where D is a diagonal matrix, to
!&gt; make its rows and columns closer in norm and the condition numbers
!&gt; of its eigenvalues and eigenvectors smaller.  The computed
!&gt; reciprocal condition numbers correspond to the balanced matrix.
!&gt; Permuting rows and columns will not change the condition numbers
!&gt; (in exact arithmetic) but diagonal scaling will.  For further
!&gt; explanation of balancing, see section 4.10.2 of the LAPACK
!&gt; Users' Guide.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>BALANC</i></p>
<pre>!&gt;          BALANC is CHARACTER*1
!&gt;          Indicates how the input matrix should be diagonally scaled
!&gt;          and/or permuted to improve the conditioning of its
!&gt;          eigenvalues.
!&gt;          = 'N': Do not diagonally scale or permute;
!&gt;          = 'P': Perform permutations to make the matrix more nearly
!&gt;                 upper triangular. Do not diagonally scale;
!&gt;          = 'S': Diagonally scale the matrix, ie. replace A by
!&gt;                 D*A*D**(-1), where D is a diagonal matrix chosen
!&gt;                 to make the rows and columns of A more equal in
!&gt;                 norm. Do not permute;
!&gt;          = 'B': Both diagonally scale and permute A.
!&gt;
!&gt;          Computed reciprocal condition numbers will be for the matrix
!&gt;          after balancing and/or permuting. Permuting does not change
!&gt;          condition numbers (in exact arithmetic), but balancing does.
!&gt; </pre>
<p><i>JOBVL</i></p>

<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVL must = 'V'.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt;          If SENSE = 'E' or 'B', JOBVR must = 'V'.
!&gt; </pre>
<p><i>SENSE</i></p>

<pre>!&gt;          SENSE is CHARACTER*1
!&gt;          Determines which reciprocal condition numbers are computed.
!&gt;          = 'N': None are computed;
!&gt;          = 'E': Computed for eigenvalues only;
!&gt;          = 'V': Computed for right eigenvectors only;
!&gt;          = 'B': Computed for eigenvalues and right eigenvectors.
!&gt;
!&gt;          If SENSE = 'E' or 'B', both left and right eigenvectors
!&gt;          must also be computed (JOBVL = 'V' and JOBVR = 'V').
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.  If JOBVL = 'V' or
!&gt;          JOBVR = 'V', A contains the Schur form of the balanced
!&gt;          version of the matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;          W contains the computed eigenvalues.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          u(j) = VL(:,j), the j-th column of VL.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          v(j) = VR(:,j), the j-th column of VR.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1; if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are integer values determined when A was
!&gt;          balanced.  The balanced A(i,j) = 0 if I &gt; J and
!&gt;          J = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          when balancing A.  If P(j) is the index of the row and column
!&gt;          interchanged with row and column j, and D(j) is the scaling
!&gt;          factor applied to row and column j, then
!&gt;          SCALE(J) = P(J),    for J = 1,...,ILO-1
!&gt;                   = D(J),    for J = ILO,...,IHI
!&gt;                   = P(J)     for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>ABNRM</i></p>

<pre>!&gt;          ABNRM is DOUBLE PRECISION
!&gt;          The one-norm of the balanced matrix (the maximum
!&gt;          of the sum of absolute values of elements of any column).
!&gt; </pre>
<p><i>RCONDE</i></p>

<pre>!&gt;          RCONDE is DOUBLE PRECISION array, dimension (N)
!&gt;          RCONDE(j) is the reciprocal condition number of the j-th
!&gt;          eigenvalue.
!&gt; </pre>
<p><i>RCONDV</i></p>

<pre>!&gt;          RCONDV is DOUBLE PRECISION array, dimension (N)
!&gt;          RCONDV(j) is the reciprocal condition number of the j-th
!&gt;          right eigenvector.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  If SENSE = 'N' or 'E',
!&gt;          LWORK &gt;= max(1,2*N), and if SENSE = 'V' or 'B',
!&gt;          LWORK &gt;= N*N+2*N.
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors or condition numbers
!&gt;                have been computed; elements 1:ILO-1 and i+1:N of W
!&gt;                contain eigenvalues which have converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
