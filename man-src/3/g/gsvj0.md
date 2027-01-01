---
title: "gsvj0(3)"
name: "gsvj0"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsvj0/"
description: "gsvj0 – gsvj0: step in gesvj"
---

<p>gsvj0 – gsvj0: step in gesvj</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgsvj0 (jobv, m, n, a, lda, d, sva, mv, v, ldv, eps, sfmin, tol, nsweep, work, lwork, info) CGSVJ0 pre-processor for the routine cgesvj. subroutine dgsvj0 (jobv, m, n, a, lda, d, sva, mv, v, ldv, eps, sfmin, tol, nsweep, work, lwork, info) DGSVJ0 pre-processor for the routine dgesvj. subroutine sgsvj0 (jobv, m, n, a, lda, d, sva, mv, v, ldv, eps, sfmin, tol, nsweep, work, lwork, info) SGSVJ0 pre-processor for the routine sgesvj. subroutine zgsvj0 (jobv, m, n, a, lda, d, sva, mv, v, ldv, eps, sfmin, tol, nsweep, work, lwork, info) ZGSVJ0 pre-processor for the routine zgesvj.</p> <h2>Function Documentation</h2> <h3>subroutine cgsvj0 (character*1 jobv, integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( n ) d, real, dimension( n ) sva, integer mv, complex, dimension( ldv, * ) v, integer ldv, real eps, real sfmin, real tol, integer nsweep, complex, dimension( lwork ) work, integer lwork, integer info)</h3>
<p><b>CGSVJ0</b> pre-processor for the routine cgesvj.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGSVJ0 is called from CGESVJ as a pre-processor and that is its main
!&gt; purpose. It applies Jacobi rotations in the same way as CGESVJ does, but
!&gt; it does not check convergence (stopping criterion). Few tuning
!&gt; parameters (marked by [TP]) are available for the implementer.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBV</i></p>
<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether the output from this procedure is used
!&gt;          to compute the matrix V:
!&gt;          = 'V': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the N-by-N array V.
!&gt;                (See the description of V.)
!&gt;          = 'A': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the MV-by-N array V.
!&gt;                (See the descriptions of MV and V.)
!&gt;          = 'N': the Jacobi rotations are not accumulated.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, M-by-N matrix A, such that A*diag(D) represents
!&gt;          the input matrix.
!&gt;          On exit,
!&gt;          A_onexit * diag(D_onexit) represents the input matrix A*diag(D)
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of D, TOL and NSWEEP.)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          The array D accumulates the scaling factors from the complex scaled
!&gt;          Jacobi rotations.
!&gt;          On entry, A*diag(D) represents the input matrix.
!&gt;          On exit, A_onexit*diag(D_onexit) represents the input matrix
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of A, TOL and NSWEEP.)
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is REAL array, dimension (N)
!&gt;          On entry, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix A*diag(D).
!&gt;          On exit, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix A_onexit*diag(D_onexit).
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then MV is not referenced.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,N)
!&gt;          If JOBV = 'V' then N rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'A' then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V', LDV &gt;= N.
!&gt;          If JOBV = 'A', LDV &gt;= MV.
!&gt; </pre>
<p><i>EPS</i></p>

<pre>!&gt;          EPS is REAL
!&gt;          EPS = SLAMCH('Epsilon')
!&gt; </pre>
<p><i>SFMIN</i></p>

<pre>!&gt;          SFMIN is REAL
!&gt;          SFMIN = SLAMCH('Safe Minimum')
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is REAL
!&gt;          TOL is the threshold for Jacobi rotations. For a pair
!&gt;          A(:,p), A(:,q) of pivot columns, the Jacobi rotation is
!&gt;          applied only if ABS(COS(angle(A(:,p),A(:,q)))) &gt; TOL.
!&gt; </pre>
<p><i>NSWEEP</i></p>

<pre>!&gt;          NSWEEP is INTEGER
!&gt;          NSWEEP is the number of sweeps of Jacobi rotations to be
!&gt;          performed.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          LWORK is the dimension of WORK. LWORK &gt;= M.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>CGSVJ0 is used just to enable CGESVJ to call a simplified version of itself to work on a submatrix of the original matrix.</p>
<p><b>Contributor:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia)</p>
<p><b>Bugs, Examples and Comments:</b></p>
<p>Please report all bugs and send interesting test examples and comments to drmac@math.hr. Thank you.</p> <h3>subroutine dgsvj0 (character*1 jobv, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( n ) d, double precision, dimension( n ) sva, integer mv, double precision, dimension( ldv, * ) v, integer ldv, double precision eps, double precision sfmin, double precision tol, integer nsweep, double precision, dimension( lwork ) work, integer lwork, integer info)</h3>
<p><b>DGSVJ0</b> pre-processor for the routine dgesvj.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGSVJ0 is called from DGESVJ as a pre-processor and that is its main
!&gt; purpose. It applies Jacobi rotations in the same way as DGESVJ does, but
!&gt; it does not check convergence (stopping criterion). Few tuning
!&gt; parameters (marked by [TP]) are available for the implementer.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBV</i></p>
<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether the output from this procedure is used
!&gt;          to compute the matrix V:
!&gt;          = 'V': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the N-by-N array V.
!&gt;                (See the description of V.)
!&gt;          = 'A': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the MV-by-N array V.
!&gt;                (See the descriptions of MV and V.)
!&gt;          = 'N': the Jacobi rotations are not accumulated.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, M-by-N matrix A, such that A*diag(D) represents
!&gt;          the input matrix.
!&gt;          On exit,
!&gt;          A_onexit * D_onexit represents the input matrix A*diag(D)
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of D, TOL and NSWEEP.)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The array D accumulates the scaling factors from the fast scaled
!&gt;          Jacobi rotations.
!&gt;          On entry, A*diag(D) represents the input matrix.
!&gt;          On exit, A_onexit*diag(D_onexit) represents the input matrix
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of A, TOL and NSWEEP.)
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix A*diag(D).
!&gt;          On exit, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix onexit*diag(D_onexit).
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then MV is not referenced.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,N)
!&gt;          If JOBV = 'V' then N rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'A' then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V', LDV &gt;= N.
!&gt;          If JOBV = 'A', LDV &gt;= MV.
!&gt; </pre>
<p><i>EPS</i></p>

<pre>!&gt;          EPS is DOUBLE PRECISION
!&gt;          EPS = DLAMCH('Epsilon')
!&gt; </pre>
<p><i>SFMIN</i></p>

<pre>!&gt;          SFMIN is DOUBLE PRECISION
!&gt;          SFMIN = DLAMCH('Safe Minimum')
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is DOUBLE PRECISION
!&gt;          TOL is the threshold for Jacobi rotations. For a pair
!&gt;          A(:,p), A(:,q) of pivot columns, the Jacobi rotation is
!&gt;          applied only if DABS(COS(angle(A(:,p),A(:,q)))) &gt; TOL.
!&gt; </pre>
<p><i>NSWEEP</i></p>

<pre>!&gt;          NSWEEP is INTEGER
!&gt;          NSWEEP is the number of sweeps of Jacobi rotations to be
!&gt;          performed.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          LWORK is the dimension of WORK. LWORK &gt;= M.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>DGSVJ0 is used just to enable DGESVJ to call a simplified version of itself to work on a submatrix of the original matrix.</p>
<p><b>Contributors:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia) and Kresimir Veselic (Hagen, Germany)</p>
<p><b>Bugs, Examples and Comments:</b></p>
<p>Please report all bugs and send interesting test examples and comments to drmac@math.hr. Thank you.</p> <h3>subroutine sgsvj0 (character*1 jobv, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( n ) d, real, dimension( n ) sva, integer mv, real, dimension( ldv, * ) v, integer ldv, real eps, real sfmin, real tol, integer nsweep, real, dimension( lwork ) work, integer lwork, integer info)</h3>
<p><b>SGSVJ0</b> pre-processor for the routine sgesvj.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGSVJ0 is called from SGESVJ as a pre-processor and that is its main
!&gt; purpose. It applies Jacobi rotations in the same way as SGESVJ does, but
!&gt; it does not check convergence (stopping criterion). Few tuning
!&gt; parameters (marked by [TP]) are available for the implementer.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBV</i></p>
<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether the output from this procedure is used
!&gt;          to compute the matrix V:
!&gt;          = 'V': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the N-by-N array V.
!&gt;                (See the description of V.)
!&gt;          = 'A': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the MV-by-N array V.
!&gt;                (See the descriptions of MV and V.)
!&gt;          = 'N': the Jacobi rotations are not accumulated.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, M-by-N matrix A, such that A*diag(D) represents
!&gt;          the input matrix.
!&gt;          On exit,
!&gt;          A_onexit * D_onexit represents the input matrix A*diag(D)
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of D, TOL and NSWEEP.)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The array D accumulates the scaling factors from the fast scaled
!&gt;          Jacobi rotations.
!&gt;          On entry, A*diag(D) represents the input matrix.
!&gt;          On exit, A_onexit*diag(D_onexit) represents the input matrix
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of A, TOL and NSWEEP.)
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is REAL array, dimension (N)
!&gt;          On entry, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix A*diag(D).
!&gt;          On exit, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix onexit*diag(D_onexit).
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then MV is not referenced.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,N)
!&gt;          If JOBV = 'V' then N rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'A' then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V', LDV &gt;= N.
!&gt;          If JOBV = 'A', LDV &gt;= MV.
!&gt; </pre>
<p><i>EPS</i></p>

<pre>!&gt;          EPS is REAL
!&gt;          EPS = SLAMCH('Epsilon')
!&gt; </pre>
<p><i>SFMIN</i></p>

<pre>!&gt;          SFMIN is REAL
!&gt;          SFMIN = SLAMCH('Safe Minimum')
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is REAL
!&gt;          TOL is the threshold for Jacobi rotations. For a pair
!&gt;          A(:,p), A(:,q) of pivot columns, the Jacobi rotation is
!&gt;          applied only if ABS(COS(angle(A(:,p),A(:,q)))) &gt; TOL.
!&gt; </pre>
<p><i>NSWEEP</i></p>

<pre>!&gt;          NSWEEP is INTEGER
!&gt;          NSWEEP is the number of sweeps of Jacobi rotations to be
!&gt;          performed.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          LWORK is the dimension of WORK. LWORK &gt;= M.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>SGSVJ0 is used just to enable SGESVJ to call a simplified version of itself to work on a submatrix of the original matrix.</p>
<p><b>Contributors:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia) and Kresimir Veselic (Hagen, Germany)</p>
<p><b>Bugs, Examples and Comments:</b></p>
<p>Please report all bugs and send interesting test examples and comments to drmac@math.hr. Thank you.</p> <h3>subroutine zgsvj0 (character*1 jobv, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( n ) d, double precision, dimension( n ) sva, integer mv, complex*16, dimension( ldv, * ) v, integer ldv, double precision eps, double precision sfmin, double precision tol, integer nsweep, complex*16, dimension( lwork ) work, integer lwork, integer info)</h3>
<p><b> ZGSVJ0 pre-processor for the routine zgesvj. </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGSVJ0 is called from ZGESVJ as a pre-processor and that is its main
!&gt; purpose. It applies Jacobi rotations in the same way as ZGESVJ does, but
!&gt; it does not check convergence (stopping criterion). Few tuning
!&gt; parameters (marked by [TP]) are available for the implementer.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBV</i></p>
<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether the output from this procedure is used
!&gt;          to compute the matrix V:
!&gt;          = 'V': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the N-by-N array V.
!&gt;                (See the description of V.)
!&gt;          = 'A': the product of the Jacobi rotations is accumulated
!&gt;                 by postmultiplying the MV-by-N array V.
!&gt;                (See the descriptions of MV and V.)
!&gt;          = 'N': the Jacobi rotations are not accumulated.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, M-by-N matrix A, such that A*diag(D) represents
!&gt;          the input matrix.
!&gt;          On exit,
!&gt;          A_onexit * diag(D_onexit) represents the input matrix A*diag(D)
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of D, TOL and NSWEEP.)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          The array D accumulates the scaling factors from the complex scaled
!&gt;          Jacobi rotations.
!&gt;          On entry, A*diag(D) represents the input matrix.
!&gt;          On exit, A_onexit*diag(D_onexit) represents the input matrix
!&gt;          post-multiplied by a sequence of Jacobi rotations, where the
!&gt;          rotation threshold and the total number of sweeps are given in
!&gt;          TOL and NSWEEP, respectively.
!&gt;          (See the descriptions of A, TOL and NSWEEP.)
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix A*diag(D).
!&gt;          On exit, SVA contains the Euclidean norms of the columns of
!&gt;          the matrix A_onexit*diag(D_onexit).
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then MV is not referenced.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,N)
!&gt;          If JOBV = 'V' then N rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'A' then MV rows of V are post-multiplied by a
!&gt;                           sequence of Jacobi rotations.
!&gt;          If JOBV = 'N',   then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V,  LDV &gt;= 1.
!&gt;          If JOBV = 'V', LDV &gt;= N.
!&gt;          If JOBV = 'A', LDV &gt;= MV.
!&gt; </pre>
<p><i>EPS</i></p>

<pre>!&gt;          EPS is DOUBLE PRECISION
!&gt;          EPS = DLAMCH('Epsilon')
!&gt; </pre>
<p><i>SFMIN</i></p>

<pre>!&gt;          SFMIN is DOUBLE PRECISION
!&gt;          SFMIN = DLAMCH('Safe Minimum')
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is DOUBLE PRECISION
!&gt;          TOL is the threshold for Jacobi rotations. For a pair
!&gt;          A(:,p), A(:,q) of pivot columns, the Jacobi rotation is
!&gt;          applied only if ABS(COS(angle(A(:,p),A(:,q)))) &gt; TOL.
!&gt; </pre>
<p><i>NSWEEP</i></p>

<pre>!&gt;          NSWEEP is INTEGER
!&gt;          NSWEEP is the number of sweeps of Jacobi rotations to be
!&gt;          performed.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          LWORK is the dimension of WORK. LWORK &gt;= M.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>ZGSVJ0 is used just to enable ZGESVJ to call a simplified version of itself to work on a submatrix of the original matrix.</p>
<p>Contributor: Zlatko Drmac (Zagreb, Croatia)</p>

<p><b>Bugs, Examples and Comments:</b></p>
<p>Please report all bugs and send interesting test examples and comments to drmac@math.hr. Thank you.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
