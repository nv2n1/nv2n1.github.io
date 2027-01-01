---
title: "gedmd(3)"
name: "gedmd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedmd/"
description: "gedmd – DMD driver, Dynamic Mode Decomposition"
---

<p>gedmd – DMD driver, Dynamic Mode Decomposition</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgedmd (jobs, jobz, jobr, jobf, whtsvd, m, n, x, ldx, y, ldy, nrnk, tol, k, eigs, z, ldz, res, b, ldb, w, ldw, s, lds, zwork, lzwork, rwork, lrwork, iwork, liwork, info) CGEDMD computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine cgedmdq (jobs, jobz, jobr, jobq, jobt, jobf, whtsvd, m, n, f, ldf, x, ldx, y, ldy, nrnk, tol, k, eigs, z, ldz, res, b, ldb, v, ldv, s, lds, zwork, lzwork, work, lwork, iwork, liwork, info) CGEDMDQ computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine dgedmd (jobs, jobz, jobr, jobf, whtsvd, m, n, x, ldx, y, ldy, nrnk, tol, k, reig, imeig, z, ldz, res, b, ldb, w, ldw, s, lds, work, lwork, iwork, liwork, info) DGEDMD computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine dgedmdq (jobs, jobz, jobr, jobq, jobt, jobf, whtsvd, m, n, f, ldf, x, ldx, y, ldy, nrnk, tol, k, reig, imeig, z, ldz, res, b, ldb, v, ldv, s, lds, work, lwork, iwork, liwork, info) DGEDMDQ computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine sgedmd (jobs, jobz, jobr, jobf, whtsvd, m, n, x, ldx, y, ldy, nrnk, tol, k, reig, imeig, z, ldz, res, b, ldb, w, ldw, s, lds, work, lwork, iwork, liwork, info) SGEDMD computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine sgedmdq (jobs, jobz, jobr, jobq, jobt, jobf, whtsvd, m, n, f, ldf, x, ldx, y, ldy, nrnk, tol, k, reig, imeig, z, ldz, res, b, ldb, v, ldv, s, lds, work, lwork, iwork, liwork, info) SGEDMDQ computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine zgedmd (jobs, jobz, jobr, jobf, whtsvd, m, n, x, ldx, y, ldy, nrnk, tol, k, eigs, z, ldz, res, b, ldb, w, ldw, s, lds, zwork, lzwork, rwork, lrwork, iwork, liwork, info) ZGEDMD computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices. subroutine zgedmdq (jobs, jobz, jobr, jobq, jobt, jobf, whtsvd, m, n, f, ldf, x, ldx, y, ldy, nrnk, tol, k, eigs, z, ldz, res, b, ldb, v, ldv, s, lds, zwork, lzwork, work, lwork, iwork, liwork, info) ZGEDMDQ computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p> <h2>Function Documentation</h2> <h3>subroutine cgedmd (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, complex(kind=wp), dimension(ldx,*), intent(inout) x, integer, intent(in) ldx, complex(kind=wp), dimension(ldy,*), intent(inout) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, complex(kind=wp), dimension(*), intent(out) eigs, complex(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, complex(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, complex(kind=wp), dimension(ldw,*), intent(out) w, integer, intent(in) ldw, complex(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, complex(kind=wp), dimension(*), intent(out) zwork, integer, intent(in) lzwork, real(kind=wp), dimension(*), intent(out) rwork, integer, intent(in) lrwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>CGEDMD</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    CGEDMD computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, CGEDMD computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, CGEDMD returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office
!&gt;    </pre> <p><b>Distribution Statement A:</b></p> 

<pre>!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product X(:,1:K)*W, where X
!&gt;           contains a POD basis (leading left singular vectors
!&gt;           of the data matrix X) and W contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of K, X, W, Z.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will be
!&gt;           computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: CGESVD (the QR SVD algorithm)
!&gt;    2 :: CGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: CGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: CGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M&gt;= 0
!&gt;    The state space dimension (the row dimension of X, Y).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshot pairs
!&gt;    (the number of columns of X and Y).
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (input/output) COMPLEX(KIND=WP) M-by-N array
!&gt;    &gt; On entry, X contains the data snapshot matrix X. It is
!&gt;    assumed that the column norms of X are in the range of
!&gt;    the normalized floating point numbers.
!&gt;    &lt; On exit, the leading K columns of X contain a POD basis,
!&gt;    i.e. the leading K left singular vectors of the input
!&gt;    data matrix X, U(:,1:K). All N columns of X contain all
!&gt;    left singular vectors of the input matrix X.
!&gt;    See the descriptions of K, Z and W.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= M
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (input/workspace/output) COMPLEX(KIND=WP) M-by-N array
!&gt;    &gt; On entry, Y contains the data snapshot matrix Y
!&gt;    &lt; On exit,
!&gt;    If JOBR == 'R', the leading K columns of Y  contain
!&gt;    the residual vectors for the computed Ritz pairs.
!&gt;    See the description of RES.
!&gt;    If JOBR == 'N', Y contains the original input data,
!&gt;                    scaled according to the value of JOBS.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= M
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the descriptions of TOL and  K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the POD basis for the data snapshot
!&gt;    matrix X and the number of the computed Ritz pairs.
!&gt;    The value of K is determined according to the rule set
!&gt;    by the parameters NRNK and TOL.
!&gt;    See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>EIGS</i></p>

<pre>!&gt;    EIGS (output) COMPLEX(KIND=WP) N-by-1 array
!&gt;    The leading K (K&lt;=N) entries of EIGS contain
!&gt;    the computed eigenvalues (Ritz values).
!&gt;    See the descriptions of K, and Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) COMPLEX(KIND=WP)  M-by-N array
!&gt;    If JOBZ =='V' then Z contains the  Ritz vectors.  Z(:,i)
!&gt;    is an eigenvector of the i-th Ritz value; ||Z(:,i)||_2=1.
!&gt;    If JOBZ == 'F', then the Z(:,i)'s are given implicitly as
!&gt;    the columns of X(:,1:K)*W(1:K,1:K), i.e. X(:,1:K)*W(:,i)
!&gt;    is an eigenvector corresponding to EIGS(i). The columns
!&gt;    of W(1:k,1:K) are the computed eigenvectors of the
!&gt;    K-by-K Rayleigh quotient.
!&gt;    See the descriptions of EIGS, X and W.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) N-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs,
!&gt;    RES(i) = || A * Z(:,i) - EIGS(i)*Z(:,i))||_2.
!&gt;    See the description of EIGS and Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) COMPLEX(KIND=WP)  M-by-N array.
!&gt;    IF JOBF =='R', B(1:M,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:M,1:K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    See the descriptions of X, W, K.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= M
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>W</i></p>

<pre>!&gt;    W (workspace/output) COMPLEX(KIND=WP) N-by-N array
!&gt;    On exit, W(1:K,1:K) contains the K computed
!&gt;    eigenvectors of the matrix Rayleigh quotient.
!&gt;    The Ritz vectors (returned in Z) are the
!&gt;    product of X (containing a POD basis for the input
!&gt;    matrix X) and W. See the descriptions of K, S, X and Z.
!&gt;    W is also used as a workspace to temporarily store the
!&gt;    right singular vectors of X.
!&gt;    </pre>
<p><i>LDW</i></p>

<pre>!&gt;    LDW (input) INTEGER, LDW &gt;= N
!&gt;    The leading dimension of the array W.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (workspace/output) COMPLEX(KIND=WP) N-by-N array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by CGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>ZWORK</i></p>

<pre>!&gt;    ZWORK (workspace/output) COMPLEX(KIND=WP) LZWORK-by-1 array
!&gt;    ZWORK is used as complex workspace in the complex SVD, as
!&gt;    specified by WHTSVD (1,2, 3 or 4) and for CGEEV for computing
!&gt;    the eigenvalues of a Rayleigh quotient.
!&gt;    If the call to CGEDMD is only workspace query, then
!&gt;    ZWORK(1) contains the minimal complex workspace length and
!&gt;    ZWORK(2) is the optimal complex workspace length.
!&gt;    Hence, the length of work is at least 2.
!&gt;    See the description of LZWORK.
!&gt;    </pre>
<p><i>LZWORK</i></p>

<pre>!&gt;    LZWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector ZWORK.
!&gt;    LZWORK is calculated as MAX(LZWORK_SVD, LZWORK_CGEEV),
!&gt;    where LZWORK_CGEEV = MAX( 1, 2*N )  and the minimal
!&gt;    LZWORK_SVD is calculated as follows
!&gt;    If WHTSVD == 1 :: CGESVD ::
!&gt;       LZWORK_SVD = MAX(1,2*MIN(M,N)+MAX(M,N))
!&gt;    If WHTSVD == 2 :: CGESDD ::
!&gt;       LZWORK_SVD = 2*MIN(M,N)*MIN(M,N)+2*MIN(M,N)+MAX(M,N)
!&gt;    If WHTSVD == 3 :: CGESVDQ ::
!&gt;       LZWORK_SVD = obtainable by a query
!&gt;    If WHTSVD == 4 :: CGEJSV ::
!&gt;       LZWORK_SVD = obtainable by a query
!&gt;    If on entry LZWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths and returns them in
!&gt;    LZWORK(1) and LZWORK(2), respectively.
!&gt;    </pre>
<p><i>RWORK</i></p>

<pre>!&gt;    RWORK (workspace/output) REAL(KIND=WP) LRWORK-by-1 array
!&gt;    On exit, RWORK(1:N) contains the singular values of
!&gt;    X (for JOBS=='N') or column scaled X (JOBS=='S', 'C').
!&gt;    If WHTSVD==4, then RWORK(N+1) and RWORK(N+2) contain
!&gt;    scaling factor RWORK(N+2)/RWORK(N+1) used to scale X
!&gt;    and Y to avoid overflow in the SVD of X.
!&gt;    This may be of interest if the scaling option is off
!&gt;    and as many as possible smallest eigenvalues are
!&gt;    desired to the highest feasible accuracy.
!&gt;    If the call to CGEDMD is only workspace query, then
!&gt;    RWORK(1) contains the minimal workspace length.
!&gt;    See the description of LRWORK.
!&gt;    </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;    LRWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector RWORK.
!&gt;    LRWORK is calculated as follows:
!&gt;    LRWORK = MAX(1, N+LRWORK_SVD,N+LRWORK_CGEEV), where
!&gt;    LRWORK_CGEEV = MAX(1,2*N) and RWORK_SVD is the real workspace
!&gt;    for the SVD subroutine determined by the input parameter
!&gt;    WHTSVD.
!&gt;    If WHTSVD == 1 :: CGESVD ::
!&gt;       LRWORK_SVD = 5*MIN(M,N)
!&gt;    If WHTSVD == 2 :: CGESDD ::
!&gt;       LRWORK_SVD =  MAX(5*MIN(M,N)*MIN(M,N)+7*MIN(M,N),
!&gt;       2*MAX(M,N)*MIN(M,N)+2*MIN(M,N)*MIN(M,N)+MIN(M,N) ) )
!&gt;    If WHTSVD == 3 :: CGESVDQ ::
!&gt;       LRWORK_SVD = obtainable by a query
!&gt;    If WHTSVD == 4 :: CGEJSV ::
!&gt;       LRWORK_SVD = obtainable by a query
!&gt;    If on entry LRWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    real workspace length and returns it in RWORK(1).
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M,N))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M+N-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M+3*N)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for  ZWORK, RWORK and
!&gt;    IWORK. See the descriptions of ZWORK, RWORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine cgedmdq (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobq, character, intent(in) jobt, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, complex(kind=wp), dimension(ldf,*), intent(inout) f, integer, intent(in) ldf, complex(kind=wp), dimension(ldx,*), intent(out) x, integer, intent(in) ldx, complex(kind=wp), dimension(ldy,*), intent(out) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, complex(kind=wp), dimension(*), intent(out) eigs, complex(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, complex(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, complex(kind=wp), dimension(ldv,*), intent(out) v, integer, intent(in) ldv, complex(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, complex(kind=wp), dimension(*), intent(out) zwork, integer, intent(in) lzwork, real(kind=wp), dimension(*), intent(out) work, integer, intent(in) lwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>CGEDMDQ</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    CGEDMDQ computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices, using a QR factorization
!&gt;    based compression of the data. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, CGEDMDQ computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, CGEDMDQ returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix. The data snapshots are the columns
!&gt;    of F. The leading N-1 columns of F are denoted X and the
!&gt;    trailing N-1 columns are denoted Y.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Z*V, where Z
!&gt;           is orthonormal and V contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of F, V, Z.
!&gt;    'Q' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Q*Z, where Z
!&gt;           contains the eigenvectors of the compression of the
!&gt;           underlying discretised operator onto the span of
!&gt;           the data snapshots. See the descriptions of F, V, Z.
!&gt;           Q is from the inital QR facorization.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will
!&gt;           be computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;    JOBQ (input) CHARACTER*1
!&gt;    Specifies whether to explicitly compute and return the
!&gt;    unitary matrix from the QR factorization.
!&gt;    'Q' :: The matrix Q of the QR factorization of the data
!&gt;           snapshot matrix is computed and stored in the
!&gt;           array F. See the description of F.
!&gt;    'N' :: The matrix Q is not explicitly computed.
!&gt;    </pre>
<p><i>JOBT</i></p>

<pre>!&gt;    JOBT (input) CHARACTER*1
!&gt;    Specifies whether to return the upper triangular factor
!&gt;    from the QR factorization.
!&gt;    'R' :: The matrix R of the QR factorization of the data
!&gt;           snapshot matrix F is returned in the array Y.
!&gt;           See the description of Y and Further details.
!&gt;    'N' :: The matrix R is not returned.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    To be useful on exit, this option needs JOBQ='Q'.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: CGESVD (the QR SVD algorithm)
!&gt;    2 :: CGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: CGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: CGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M &gt;= 0
!&gt;    The state space dimension (the number of rows of F).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshots from a single trajectory,
!&gt;    taken at equidistant discrete times. This is the
!&gt;    number of columns of F.
!&gt;    </pre>
<p><i>F</i></p>

<pre>!&gt;    F (input/output) COMPLEX(KIND=WP) M-by-N array
!&gt;    &gt; On entry,
!&gt;    the columns of F are the sequence of data snapshots
!&gt;    from a single trajectory, taken at equidistant discrete
!&gt;    times. It is assumed that the column norms of F are
!&gt;    in the range of the normalized floating point numbers.
!&gt;    &lt; On exit,
!&gt;    If JOBQ == 'Q', the array F contains the orthogonal
!&gt;    matrix/factor of the QR factorization of the initial
!&gt;    data snapshots matrix F. See the description of JOBQ.
!&gt;    If JOBQ == 'N', the entries in F strictly below the main
!&gt;    diagonal contain, column-wise, the information on the
!&gt;    Householder vectors, as returned by CGEQRF. The
!&gt;    remaining information to restore the orthogonal matrix
!&gt;    of the initial QR factorization is stored in ZWORK(1:MIN(M,N)).
!&gt;    See the description of ZWORK.
!&gt;    </pre>
<p><i>LDF</i></p>

<pre>!&gt;    LDF (input) INTEGER, LDF &gt;= M
!&gt;    The leading dimension of the array F.
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (workspace/output) COMPLEX(KIND=WP) MIN(M,N)-by-(N-1) array
!&gt;    X is used as workspace to hold representations of the
!&gt;    leading N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit, the leading K columns of X contain the leading
!&gt;    K left singular vectors of the above described content
!&gt;    of X. To lift them to the space of the left singular
!&gt;    vectors U(:,1:K) of the input data, pre-multiply with the
!&gt;    Q factor from the initial QR factorization.
!&gt;    See the descriptions of F, K, V  and Z.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= N
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (workspace/output) COMPLEX(KIND=WP) MIN(M,N)-by-(N) array
!&gt;    Y is used as workspace to hold representations of the
!&gt;    trailing N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit,
!&gt;    If JOBT == 'R', Y contains the MIN(M,N)-by-N upper
!&gt;    triangular factor from the QR factorization of the data
!&gt;    snapshot matrix F.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= N
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N-1 :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the description of K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the SVD/POD basis for the leading N-1
!&gt;    data snapshots (columns of F) and the number of the
!&gt;    computed Ritz pairs. The value of K is determined
!&gt;    according to the rule set by the parameters NRNK and
!&gt;    TOL. See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>EIGS</i></p>

<pre>!&gt;    EIGS (output) COMPLEX(KIND=WP) (N-1)-by-1 array
!&gt;    The leading K (K&lt;=N-1) entries of EIGS contain
!&gt;    the computed eigenvalues (Ritz values).
!&gt;    See the descriptions of K, and Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) COMPLEX(KIND=WP)  M-by-(N-1) array
!&gt;    If JOBZ =='V' then Z contains the Ritz vectors. Z(:,i)
!&gt;    is an eigenvector of the i-th Ritz value; ||Z(:,i)||_2=1.
!&gt;    If JOBZ == 'F', then the Z(:,i)'s are given implicitly as
!&gt;    Z*V, where Z contains orthonormal matrix (the product of
!&gt;    Q from the initial QR factorization and the SVD/POD_basis
!&gt;    returned by CGEDMD in X) and the second factor (the
!&gt;    eigenvectors of the Rayleigh quotient) is in the array V,
!&gt;    as returned by CGEDMD. That is,  X(:,1:K)*V(:,i)
!&gt;    is an eigenvector corresponding to EIGS(i). The columns
!&gt;    of V(1:K,1:K) are the computed eigenvectors of the
!&gt;    K-by-K Rayleigh quotient.
!&gt;    See the descriptions of EIGS, X and V.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs,
!&gt;    RES(i) = || A * Z(:,i) - EIGS(i)*Z(:,i))||_2.
!&gt;    See the description of EIGS and Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) COMPLEX(KIND=WP)  MIN(M,N)-by-(N-1) array.
!&gt;    IF JOBF =='R', B(1:N,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:N,1;K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    In both cases, the content of B can be lifted to the
!&gt;    original dimension of the input data by pre-multiplying
!&gt;    with the Q factor from the initial QR factorization.
!&gt;    Here A denotes a compression of the underlying operator.
!&gt;    See the descriptions of F and X.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= MIN(M,N)
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>V</i></p>

<pre>!&gt;    V (workspace/output) COMPLEX(KIND=WP) (N-1)-by-(N-1) array
!&gt;    On exit, V(1:K,1:K) V contains the K eigenvectors of
!&gt;    the Rayleigh quotient. The Ritz vectors
!&gt;    (returned in Z) are the product of Q from the initial QR
!&gt;    factorization (see the description of F) X (see the
!&gt;    description of X) and V.
!&gt;    </pre>
<p><i>LDV</i></p>

<pre>!&gt;    LDV (input) INTEGER, LDV &gt;= N-1
!&gt;    The leading dimension of the array V.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (output) COMPLEX(KIND=WP) (N-1)-by-(N-1) array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by CGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N-1
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>ZWORK</i></p>

<pre>!&gt;    ZWORK (workspace/output) COMPLEX(KIND=WP) LWORK-by-1 array
!&gt;    On exit,
!&gt;    ZWORK(1:MIN(M,N)) contains the scalar factors of the
!&gt;    elementary reflectors as returned by CGEQRF of the
!&gt;    M-by-N input matrix F.
!&gt;    If the call to CGEDMDQ is only workspace query, then
!&gt;    ZWORK(1) contains the minimal complex workspace length and
!&gt;    ZWORK(2) is the optimal complex workspace length.
!&gt;    Hence, the length of work is at least 2.
!&gt;    See the description of LZWORK.
!&gt;    </pre>
<p><i>LZWORK</i></p>

<pre>!&gt;    LZWORK (input) INTEGER
!&gt;    The minimal length of the  workspace vector ZWORK.
!&gt;    LZWORK is calculated as follows:
!&gt;    Let MLWQR  = N (minimal workspace for CGEQRF[M,N])
!&gt;        MLWDMD = minimal workspace for CGEDMD (see the
!&gt;                 description of LWORK in CGEDMD)
!&gt;        MLWMQR = N (minimal workspace for
!&gt;                   ZUNMQR['L','N',M,N,N])
!&gt;        MLWGQR = N (minimal workspace for ZUNGQR[M,N,N])
!&gt;        MINMN  = MIN(M,N)
!&gt;    Then
!&gt;    LZWORK = MAX(2, MIN(M,N)+MLWQR, MINMN+MLWDMD)
!&gt;    is further updated as follows:
!&gt;       if   JOBZ == 'V' or JOBZ == 'F' THEN
!&gt;            LZWORK = MAX( LZWORK, MINMN+MLWMQR )
!&gt;       if   JOBQ == 'Q' THEN
!&gt;            LZWORK = MAX( ZLWORK, MINMN+MLWGQR)
!&gt;    </pre>
<p><i>WORK</i></p>

<pre>!&gt;    WORK (workspace/output) REAL(KIND=WP) LWORK-by-1 array
!&gt;    On exit,
!&gt;    WORK(1:N-1) contains the singular values of
!&gt;    the input submatrix F(1:M,1:N-1).
!&gt;    If the call to CGEDMDQ is only workspace query, then
!&gt;    WORK(1) contains the minimal workspace length and
!&gt;    WORK(2) is the optimal workspace length. hence, the
!&gt;    length of work is at least 2.
!&gt;    See the description of LWORK.
!&gt;    </pre>
<p><i>LWORK</i></p>

<pre>!&gt;    LWORK (input) INTEGER
!&gt;    The minimal length of the  workspace vector WORK.
!&gt;    LWORK is the same as in CGEDMD, because in CGEDMDQ
!&gt;    only CGEDMD requires real workspace for snapshots
!&gt;    of dimensions MIN(M,N)-by-(N-1).
!&gt;    If on entry LWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    Let M1=MIN(M,N), N1=N-1. Then
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M,N))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M+N-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M+3*N)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine dgedmd (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, real(kind=wp), dimension(ldx,*), intent(inout) x, integer, intent(in) ldx, real(kind=wp), dimension(ldy,*), intent(inout) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, real(kind=wp), dimension(*), intent(out) reig, real(kind=wp), dimension(*), intent(out) imeig, real(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, real(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, real(kind=wp), dimension(ldw,*), intent(out) w, integer, intent(in) ldw, real(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, real(kind=wp), dimension(*), intent(out) work, integer, intent(in) lwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>DGEDMD</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    DGEDMD computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, DGEDMD computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, DGEDMD returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office
!&gt;    </pre> <p><b>Distribution Statement A:</b></p> 

<pre>!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) is CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product X(:,1:K)*W, where X
!&gt;           contains a POD basis (leading left singular vectors
!&gt;           of the data matrix X) and W contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of K, X, W, Z.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will be
!&gt;           computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: DGESVD (the QR SVD algorithm)
!&gt;    2 :: DGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: DGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: DGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M&gt;= 0
!&gt;    The state space dimension (the row dimension of X, Y).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshot pairs
!&gt;    (the number of columns of X and Y).
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (input/output) REAL(KIND=WP) M-by-N array
!&gt;    &gt; On entry, X contains the data snapshot matrix X. It is
!&gt;    assumed that the column norms of X are in the range of
!&gt;    the normalized floating point numbers.
!&gt;    &lt; On exit, the leading K columns of X contain a POD basis,
!&gt;    i.e. the leading K left singular vectors of the input
!&gt;    data matrix X, U(:,1:K). All N columns of X contain all
!&gt;    left singular vectors of the input matrix X.
!&gt;    See the descriptions of K, Z and W.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= M
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (input/workspace/output) REAL(KIND=WP) M-by-N array
!&gt;    &gt; On entry, Y contains the data snapshot matrix Y
!&gt;    &lt; On exit,
!&gt;    If JOBR == 'R', the leading K columns of Y  contain
!&gt;    the residual vectors for the computed Ritz pairs.
!&gt;    See the description of RES.
!&gt;    If JOBR == 'N', Y contains the original input data,
!&gt;                    scaled according to the value of JOBS.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= M
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1).
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the descriptions of TOL and  K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the POD basis for the data snapshot
!&gt;    matrix X and the number of the computed Ritz pairs.
!&gt;    The value of K is determined according to the rule set
!&gt;    by the parameters NRNK and TOL.
!&gt;    See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>REIG</i></p>

<pre>!&gt;    REIG (output) REAL(KIND=WP) N-by-1 array
!&gt;    The leading K (K&lt;=N) entries of REIG contain
!&gt;    the real parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    See the descriptions of K, IMEIG, and Z.
!&gt;    </pre>
<p><i>IMEIG</i></p>

<pre>!&gt;    IMEIG (output) REAL(KIND=WP) N-by-1 array
!&gt;    The leading K (K&lt;=N) entries of IMEIG contain
!&gt;    the imaginary parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    The eigenvalues are determined as follows:
!&gt;    If IMEIG(i) == 0, then the corresponding eigenvalue is
!&gt;    real, LAMBDA(i) = REIG(i).
!&gt;    If IMEIG(i)&gt;0, then the corresponding complex
!&gt;    conjugate pair of eigenvalues reads
!&gt;    LAMBDA(i)   = REIG(i) + sqrt(-1)*IMAG(i)
!&gt;    LAMBDA(i+1) = REIG(i) - sqrt(-1)*IMAG(i)
!&gt;    That is, complex conjugate pairs have consecutive
!&gt;    indices (i,i+1), with the positive imaginary part
!&gt;    listed first.
!&gt;    See the descriptions of K, REIG, and Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) REAL(KIND=WP)  M-by-N array
!&gt;    If JOBZ =='V' then
!&gt;       Z contains real Ritz vectors as follows:
!&gt;       If IMEIG(i)=0, then Z(:,i) is an eigenvector of
!&gt;       the i-th Ritz value; ||Z(:,i)||_2=1.
!&gt;       If IMEIG(i) &gt; 0 (and IMEIG(i+1) &lt; 0) then
!&gt;       [Z(:,i) Z(:,i+1)] span an invariant subspace and
!&gt;       the Ritz values extracted from this subspace are
!&gt;       REIG(i) + sqrt(-1)*IMEIG(i) and
!&gt;       REIG(i) - sqrt(-1)*IMEIG(i).
!&gt;       The corresponding eigenvectors are
!&gt;       Z(:,i) + sqrt(-1)*Z(:,i+1) and
!&gt;       Z(:,i) - sqrt(-1)*Z(:,i+1), respectively.
!&gt;       || Z(:,i:i+1)||_F = 1.
!&gt;    If JOBZ == 'F', then the above descriptions hold for
!&gt;    the columns of X(:,1:K)*W(1:K,1:K), where the columns
!&gt;    of W(1:k,1:K) are the computed eigenvectors of the
!&gt;    K-by-K Rayleigh quotient. The columns of W(1:K,1:K)
!&gt;    are similarly structured: If IMEIG(i) == 0 then
!&gt;    X(:,1:K)*W(:,i) is an eigenvector, and if IMEIG(i)&gt;0
!&gt;    then X(:,1:K)*W(:,i)+sqrt(-1)*X(:,1:K)*W(:,i+1) and
!&gt;         X(:,1:K)*W(:,i)-sqrt(-1)*X(:,1:K)*W(:,i+1)
!&gt;    are the eigenvectors of LAMBDA(i), LAMBDA(i+1).
!&gt;    See the descriptions of REIG, IMEIG, X and W.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) N-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs.
!&gt;    If LAMBDA(i) is real, then
!&gt;       RES(i) = || A * Z(:,i) - LAMBDA(i)*Z(:,i))||_2.
!&gt;    If [LAMBDA(i), LAMBDA(i+1)] is a complex conjugate pair
!&gt;    then
!&gt;    RES(i)=RES(i+1) = || A * Z(:,i:i+1) - Z(:,i:i+1) *B||_F
!&gt;    where B = [ real(LAMBDA(i)) imag(LAMBDA(i)) ]
!&gt;              [-imag(LAMBDA(i)) real(LAMBDA(i)) ].
!&gt;    It holds that
!&gt;    RES(i)   = || A*ZC(:,i)   - LAMBDA(i)  *ZC(:,i)   ||_2
!&gt;    RES(i+1) = || A*ZC(:,i+1) - LAMBDA(i+1)*ZC(:,i+1) ||_2
!&gt;    where ZC(:,i)   =  Z(:,i) + sqrt(-1)*Z(:,i+1)
!&gt;          ZC(:,i+1) =  Z(:,i) - sqrt(-1)*Z(:,i+1)
!&gt;    See the description of REIG, IMEIG and Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) REAL(KIND=WP)  M-by-N array.
!&gt;    IF JOBF =='R', B(1:M,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:M,1;K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    See the descriptions of X, W, K.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= M
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>W</i></p>

<pre>!&gt;    W (workspace/output) REAL(KIND=WP) N-by-N array
!&gt;    On exit, W(1:K,1:K) contains the K computed
!&gt;    eigenvectors of the matrix Rayleigh quotient (real and
!&gt;    imaginary parts for each complex conjugate pair of the
!&gt;    eigenvalues). The Ritz vectors (returned in Z) are the
!&gt;    product of X (containing a POD basis for the input
!&gt;    matrix X) and W. See the descriptions of K, S, X and Z.
!&gt;    W is also used as a workspace to temporarily store the
!&gt;    right singular vectors of X.
!&gt;    </pre>
<p><i>LDW</i></p>

<pre>!&gt;    LDW (input) INTEGER, LDW &gt;= N
!&gt;    The leading dimension of the array W.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (workspace/output) REAL(KIND=WP) N-by-N array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by DGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>WORK</i></p>

<pre>!&gt;    WORK (workspace/output) REAL(KIND=WP) LWORK-by-1 array
!&gt;    On exit, WORK(1:N) contains the singular values of
!&gt;    X (for JOBS=='N') or column scaled X (JOBS=='S', 'C').
!&gt;    If WHTSVD==4, then WORK(N+1) and WORK(N+2) contain
!&gt;    scaling factor WORK(N+2)/WORK(N+1) used to scale X
!&gt;    and Y to avoid overflow in the SVD of X.
!&gt;    This may be of interest if the scaling option is off
!&gt;    and as many as possible smallest eigenvalues are
!&gt;    desired to the highest feasible accuracy.
!&gt;    If the call to DGEDMD is only workspace query, then
!&gt;    WORK(1) contains the minimal workspace length and
!&gt;    WORK(2) is the optimal workspace length. Hence, the
!&gt;    leng of work is at least 2.
!&gt;    See the description of LWORK.
!&gt;    </pre>
<p><i>LWORK</i></p>

<pre>!&gt;    LWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector WORK.
!&gt;    LWORK is calculated as follows:
!&gt;    If WHTSVD == 1 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,4*N)).
!&gt;       If JOBZ == 'N'  then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,3*N)).
!&gt;       Here LWORK_SVD = MAX(1,3*N+M,5*N) is the minimal
!&gt;       workspace length of DGESVD.
!&gt;    If WHTSVD == 2 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,4*N))
!&gt;       If JOBZ == 'N', then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,3*N))
!&gt;       Here LWORK_SVD = MAX(M, 5*N*N+4*N)+3*N*N is the
!&gt;       minimal workspace length of DGESDD.
!&gt;    If WHTSVD == 3 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,4*N))
!&gt;       If JOBZ == 'N', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,3*N))
!&gt;       Here LWORK_SVD = N+M+MAX(3*N+1,
!&gt;                       MAX(1,3*N+M,5*N),MAX(1,N))
!&gt;       is the minimal workspace length of DGESVDQ.
!&gt;    If WHTSVD == 4 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,4*N))
!&gt;       If JOBZ == 'N', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,3*N))
!&gt;       Here LWORK_SVD = MAX(7,2*M+N,6*N+2*N*N) is the
!&gt;       minimal workspace length of DGEJSV.
!&gt;    The above expressions are not simplified in order to
!&gt;    make the usage of WORK more transparent, and for
!&gt;    easier checking. In any case, LWORK &gt;= 2.
!&gt;    If on entry LWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M,N))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M+N-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M+3*N)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine dgedmdq (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobq, character, intent(in) jobt, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, real(kind=wp), dimension(ldf,*), intent(inout) f, integer, intent(in) ldf, real(kind=wp), dimension(ldx,*), intent(out) x, integer, intent(in) ldx, real(kind=wp), dimension(ldy,*), intent(out) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, real(kind=wp), dimension(*), intent(out) reig, real(kind=wp), dimension(*), intent(out) imeig, real(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, real(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, real(kind=wp), dimension(ldv,*), intent(out) v, integer, intent(in) ldv, real(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, real(kind=wp), dimension(*), intent(out) work, integer, intent(in) lwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>DGEDMDQ</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;     DGEDMDQ computes the Dynamic Mode Decomposition (DMD) for
!&gt;     a pair of data snapshot matrices, using a QR factorization
!&gt;     based compression of the data. For the input matrices
!&gt;     X and Y such that Y = A*X with an unaccessible matrix
!&gt;     A, DGEDMDQ computes a certain number of Ritz pairs of A using
!&gt;     the standard Rayleigh-Ritz extraction from a subspace of
!&gt;     range(X) that is determined using the leading left singular
!&gt;     vectors of X. Optionally, DGEDMDQ returns the residuals
!&gt;     of the computed Ritz pairs, the information needed for
!&gt;     a refinement of the Ritz vectors, or the eigenvectors of
!&gt;     the Exact DMD.
!&gt;     For further details see the references listed
!&gt;     below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office.
!&gt;    </pre> <p><b>Distribution Statement A:</b></p> 

<pre>!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix. The data snapshots are the columns
!&gt;    of F. The leading N-1 columns of F are denoted X and the
!&gt;    trailing N-1 columns are denoted Y.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Z*V, where Z
!&gt;           is orthonormal and V contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of F, V, Z.
!&gt;    'Q' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Q*Z, where Z
!&gt;           contains the eigenvectors of the compression of the
!&gt;           underlying discretized operator onto the span of
!&gt;           the data snapshots. See the descriptions of F, V, Z.
!&gt;           Q is from the initial QR factorization.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will
!&gt;           be computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;    JOBQ (input) CHARACTER*1
!&gt;    Specifies whether to explicitly compute and return the
!&gt;    orthogonal matrix from the QR factorization.
!&gt;    'Q' :: The matrix Q of the QR factorization of the data
!&gt;           snapshot matrix is computed and stored in the
!&gt;           array F. See the description of F.
!&gt;    'N' :: The matrix Q is not explicitly computed.
!&gt;    </pre>
<p><i>JOBT</i></p>

<pre>!&gt;    JOBT (input) CHARACTER*1
!&gt;    Specifies whether to return the upper triangular factor
!&gt;    from the QR factorization.
!&gt;    'R' :: The matrix R of the QR factorization of the data
!&gt;           snapshot matrix F is returned in the array Y.
!&gt;           See the description of Y and Further details.
!&gt;    'N' :: The matrix R is not returned.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    To be useful on exit, this option needs JOBQ='Q'.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: DGESVD (the QR SVD algorithm)
!&gt;    2 :: DGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: DGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: DGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M &gt;= 0
!&gt;    The state space dimension (the number of rows of F).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshots from a single trajectory,
!&gt;    taken at equidistant discrete times. This is the
!&gt;    number of columns of F.
!&gt;    </pre>
<p><i>F</i></p>

<pre>!&gt;    F (input/output) REAL(KIND=WP) M-by-N array
!&gt;    &gt; On entry,
!&gt;    the columns of F are the sequence of data snapshots
!&gt;    from a single trajectory, taken at equidistant discrete
!&gt;    times. It is assumed that the column norms of F are
!&gt;    in the range of the normalized floating point numbers.
!&gt;    &lt; On exit,
!&gt;    If JOBQ == 'Q', the array F contains the orthogonal
!&gt;    matrix/factor of the QR factorization of the initial
!&gt;    data snapshots matrix F. See the description of JOBQ.
!&gt;    If JOBQ == 'N', the entries in F strictly below the main
!&gt;    diagonal contain, column-wise, the information on the
!&gt;    Householder vectors, as returned by DGEQRF. The
!&gt;    remaining information to restore the orthogonal matrix
!&gt;    of the initial QR factorization is stored in WORK(1:N).
!&gt;    See the description of WORK.
!&gt;    </pre>
<p><i>LDF</i></p>

<pre>!&gt;    LDF (input) INTEGER, LDF &gt;= M
!&gt;    The leading dimension of the array F.
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (workspace/output) REAL(KIND=WP) MIN(M,N)-by-(N-1) array
!&gt;    X is used as workspace to hold representations of the
!&gt;    leading N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit, the leading K columns of X contain the leading
!&gt;    K left singular vectors of the above described content
!&gt;    of X. To lift them to the space of the left singular
!&gt;    vectors U(:,1:K)of the input data, pre-multiply with the
!&gt;    Q factor from the initial QR factorization.
!&gt;    See the descriptions of F, K, V  and Z.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= N
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (workspace/output) REAL(KIND=WP) MIN(M,N)-by-(N-1) array
!&gt;    Y is used as workspace to hold representations of the
!&gt;    trailing N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit,
!&gt;    If JOBT == 'R', Y contains the MIN(M,N)-by-N upper
!&gt;    triangular factor from the QR factorization of the data
!&gt;    snapshot matrix F.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= N
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N-1 :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the description of K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;     TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;     The tolerance for truncating small singular values.
!&gt;     See the description of NRNK.
!&gt;     </pre>
<p><i>K</i></p>

<pre>!&gt;     K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;     The dimension of the SVD/POD basis for the leading N-1
!&gt;     data snapshots (columns of F) and the number of the
!&gt;     computed Ritz pairs. The value of K is determined
!&gt;     according to the rule set by the parameters NRNK and
!&gt;     TOL. See the descriptions of NRNK and TOL.
!&gt;     </pre>
<p><i>REIG</i></p>

<pre>!&gt;    REIG (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    The leading K (K&lt;=N) entries of REIG contain
!&gt;    the real parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    See the descriptions of K, IMEIG, Z.
!&gt;    </pre>
<p><i>IMEIG</i></p>

<pre>!&gt;    IMEIG (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    The leading K (K&lt;N) entries of REIG contain
!&gt;    the imaginary parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    The eigenvalues are determined as follows:
!&gt;    If IMEIG(i) == 0, then the corresponding eigenvalue is
!&gt;    real, LAMBDA(i) = REIG(i).
!&gt;    If IMEIG(i)&gt;0, then the corresponding complex
!&gt;    conjugate pair of eigenvalues reads
!&gt;    LAMBDA(i)   = REIG(i) + sqrt(-1)*IMAG(i)
!&gt;    LAMBDA(i+1) = REIG(i) - sqrt(-1)*IMAG(i)
!&gt;    That is, complex conjugate pairs have consequtive
!&gt;    indices (i,i+1), with the positive imaginary part
!&gt;    listed first.
!&gt;    See the descriptions of K, REIG, Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) REAL(KIND=WP)  M-by-(N-1) array
!&gt;    If JOBZ =='V' then
!&gt;       Z contains real Ritz vectors as follows:
!&gt;       If IMEIG(i)=0, then Z(:,i) is an eigenvector of
!&gt;       the i-th Ritz value.
!&gt;       If IMEIG(i) &gt; 0 (and IMEIG(i+1) &lt; 0) then
!&gt;       [Z(:,i) Z(:,i+1)] span an invariant subspace and
!&gt;       the Ritz values extracted from this subspace are
!&gt;       REIG(i) + sqrt(-1)*IMEIG(i) and
!&gt;       REIG(i) - sqrt(-1)*IMEIG(i).
!&gt;       The corresponding eigenvectors are
!&gt;       Z(:,i) + sqrt(-1)*Z(:,i+1) and
!&gt;       Z(:,i) - sqrt(-1)*Z(:,i+1), respectively.
!&gt;    If JOBZ == 'F', then the above descriptions hold for
!&gt;    the columns of Z*V, where the columns of V are the
!&gt;    eigenvectors of the K-by-K Rayleigh quotient, and Z is
!&gt;    orthonormal. The columns of V are similarly structured:
!&gt;    If IMEIG(i) == 0 then Z*V(:,i) is an eigenvector, and if
!&gt;    IMEIG(i) &gt; 0 then Z*V(:,i)+sqrt(-1)*Z*V(:,i+1) and
!&gt;                      Z*V(:,i)-sqrt(-1)*Z*V(:,i+1)
!&gt;    are the eigenvectors of LAMBDA(i), LAMBDA(i+1).
!&gt;    See the descriptions of REIG, IMEIG, X and V.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs.
!&gt;    If LAMBDA(i) is real, then
!&gt;       RES(i) = || A * Z(:,i) - LAMBDA(i)*Z(:,i))||_2.
!&gt;    If [LAMBDA(i), LAMBDA(i+1)] is a complex conjugate pair
!&gt;    then
!&gt;    RES(i)=RES(i+1) = || A * Z(:,i:i+1) - Z(:,i:i+1) *B||_F
!&gt;    where B = [ real(LAMBDA(i)) imag(LAMBDA(i)) ]
!&gt;              [-imag(LAMBDA(i)) real(LAMBDA(i)) ].
!&gt;    It holds that
!&gt;    RES(i)   = || A*ZC(:,i)   - LAMBDA(i)  *ZC(:,i)   ||_2
!&gt;    RES(i+1) = || A*ZC(:,i+1) - LAMBDA(i+1)*ZC(:,i+1) ||_2
!&gt;    where ZC(:,i)   =  Z(:,i) + sqrt(-1)*Z(:,i+1)
!&gt;          ZC(:,i+1) =  Z(:,i) - sqrt(-1)*Z(:,i+1)
!&gt;    See the description of Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) REAL(KIND=WP)  MIN(M,N)-by-(N-1) array.
!&gt;    IF JOBF =='R', B(1:N,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:N,1;K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    In both cases, the content of B can be lifted to the
!&gt;    original dimension of the input data by pre-multiplying
!&gt;    with the Q factor from the initial QR factorization.
!&gt;    Here A denotes a compression of the underlying operator.
!&gt;    See the descriptions of F and X.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= MIN(M,N)
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>V</i></p>

<pre>!&gt;    V (workspace/output) REAL(KIND=WP) (N-1)-by-(N-1) array
!&gt;    On exit, V(1:K,1:K) contains the K eigenvectors of
!&gt;    the Rayleigh quotient. The eigenvectors of a complex
!&gt;    conjugate pair of eigenvalues are returned in real form
!&gt;    as explained in the description of Z. The Ritz vectors
!&gt;    (returned in Z) are the product of X and V; see
!&gt;    the descriptions of X and Z.
!&gt;    </pre>
<p><i>LDV</i></p>

<pre>!&gt;    LDV (input) INTEGER, LDV &gt;= N-1
!&gt;    The leading dimension of the array V.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (output) REAL(KIND=WP) (N-1)-by-(N-1) array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by DGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N-1
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>WORK</i></p>

<pre>!&gt;    WORK (workspace/output) REAL(KIND=WP) LWORK-by-1 array
!&gt;    On exit,
!&gt;    WORK(1:MIN(M,N)) contains the scalar factors of the
!&gt;    elementary reflectors as returned by DGEQRF of the
!&gt;    M-by-N input matrix F.
!&gt;    WORK(MIN(M,N)+1:MIN(M,N)+N-1) contains the singular values of
!&gt;    the input submatrix F(1:M,1:N-1).
!&gt;    If the call to DGEDMDQ is only workspace query, then
!&gt;    WORK(1) contains the minimal workspace length and
!&gt;    WORK(2) is the optimal workspace length. Hence, the
!&gt;    length of work is at least 2.
!&gt;    See the description of LWORK.
!&gt;    </pre>
<p><i>LWORK</i></p>

<pre>!&gt;    LWORK (input) INTEGER
!&gt;    The minimal length of the  workspace vector WORK.
!&gt;    LWORK is calculated as follows:
!&gt;    Let MLWQR  = N (minimal workspace for DGEQRF[M,N])
!&gt;        MLWDMD = minimal workspace for DGEDMD (see the
!&gt;                 description of LWORK in DGEDMD) for
!&gt;                 snapshots of dimensions MIN(M,N)-by-(N-1)
!&gt;        MLWMQR = N (minimal workspace for
!&gt;                   DORMQR['L','N',M,N,N])
!&gt;        MLWGQR = N (minimal workspace for DORGQR[M,N,N])
!&gt;    Then
!&gt;    LWORK = MAX(N+MLWQR, N+MLWDMD)
!&gt;    is updated as follows:
!&gt;       if   JOBZ == 'V' or JOBZ == 'F' THEN
!&gt;            LWORK = MAX( LWORK, MIN(M,N)+N-1+MLWMQR )
!&gt;       if   JOBQ == 'Q' THEN
!&gt;            LWORK = MAX( LWORK, MIN(M,N)+N-1+MLWGQR)
!&gt;    If on entry LWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    Let M1=MIN(M,N), N1=N-1. Then
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M1,N1))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M1+N1-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M1+3*N1)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine sgedmd (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, real(kind=wp), dimension(ldx,*), intent(inout) x, integer, intent(in) ldx, real(kind=wp), dimension(ldy,*), intent(inout) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, real(kind=wp), dimension(*), intent(out) reig, real(kind=wp), dimension(*), intent(out) imeig, real(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, real(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, real(kind=wp), dimension(ldw,*), intent(out) w, integer, intent(in) ldw, real(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, real(kind=wp), dimension(*), intent(out) work, integer, intent(in) lwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>SGEDMD</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    SGEDMD computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, SGEDMD computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, SGEDMD returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office
!&gt;    </pre> <p><b>Distribution Statement A:</b></p> 

<pre>!&gt;    Distribution Statement A:
!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product X(:,1:K)*W, where X
!&gt;           contains a POD basis (leading left singular vectors
!&gt;           of the data matrix X) and W contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of K, X, W, Z.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will be
!&gt;           computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: SGESVD (the QR SVD algorithm)
!&gt;    2 :: SGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: SGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: SGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M&gt;= 0
!&gt;    The state space dimension (the row dimension of X, Y).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshot pairs
!&gt;    (the number of columns of X and Y).
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (input/output) REAL(KIND=WP) M-by-N array
!&gt;    &gt; On entry, X contains the data snapshot matrix X. It is
!&gt;    assumed that the column norms of X are in the range of
!&gt;    the normalized floating point numbers.
!&gt;    &lt; On exit, the leading K columns of X contain a POD basis,
!&gt;    i.e. the leading K left singular vectors of the input
!&gt;    data matrix X, U(:,1:K). All N columns of X contain all
!&gt;    left singular vectors of the input matrix X.
!&gt;    See the descriptions of K, Z and W.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= M
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (input/workspace/output) REAL(KIND=WP) M-by-N array
!&gt;    &gt; On entry, Y contains the data snapshot matrix Y
!&gt;    &lt; On exit,
!&gt;    If JOBR == 'R', the leading K columns of Y  contain
!&gt;    the residual vectors for the computed Ritz pairs.
!&gt;    See the description of RES.
!&gt;    If JOBR == 'N', Y contains the original input data,
!&gt;                    scaled according to the value of JOBS.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= M
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the descriptions of TOL and  K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the POD basis for the data snapshot
!&gt;    matrix X and the number of the computed Ritz pairs.
!&gt;    The value of K is determined according to the rule set
!&gt;    by the parameters NRNK and TOL.
!&gt;    See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>REIG</i></p>

<pre>!&gt;    REIG (output) REAL(KIND=WP) N-by-1 array
!&gt;    The leading K (K&lt;=N) entries of REIG contain
!&gt;    the real parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    See the descriptions of K, IMEIG, and Z.
!&gt;    </pre>
<p><i>IMEIG</i></p>

<pre>!&gt;    IMEIG (output) REAL(KIND=WP) N-by-1 array
!&gt;    The leading K (K&lt;=N) entries of IMEIG contain
!&gt;    the imaginary parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    The eigenvalues are determined as follows:
!&gt;    If IMEIG(i) == 0, then the corresponding eigenvalue is
!&gt;    real, LAMBDA(i) = REIG(i).
!&gt;    If IMEIG(i)&gt;0, then the corresponding complex
!&gt;    conjugate pair of eigenvalues reads
!&gt;    LAMBDA(i)   = REIG(i) + sqrt(-1)*IMAG(i)
!&gt;    LAMBDA(i+1) = REIG(i) - sqrt(-1)*IMAG(i)
!&gt;    That is, complex conjugate pairs have consecutive
!&gt;    indices (i,i+1), with the positive imaginary part
!&gt;    listed first.
!&gt;    See the descriptions of K, REIG, and Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) REAL(KIND=WP)  M-by-N array
!&gt;    If JOBZ =='V' then
!&gt;       Z contains real Ritz vectors as follows:
!&gt;       If IMEIG(i)=0, then Z(:,i) is an eigenvector of
!&gt;       the i-th Ritz value; ||Z(:,i)||_2=1.
!&gt;       If IMEIG(i) &gt; 0 (and IMEIG(i+1) &lt; 0) then
!&gt;       [Z(:,i) Z(:,i+1)] span an invariant subspace and
!&gt;       the Ritz values extracted from this subspace are
!&gt;       REIG(i) + sqrt(-1)*IMEIG(i) and
!&gt;       REIG(i) - sqrt(-1)*IMEIG(i).
!&gt;       The corresponding eigenvectors are
!&gt;       Z(:,i) + sqrt(-1)*Z(:,i+1) and
!&gt;       Z(:,i) - sqrt(-1)*Z(:,i+1), respectively.
!&gt;       || Z(:,i:i+1)||_F = 1.
!&gt;    If JOBZ == 'F', then the above descriptions hold for
!&gt;    the columns of X(:,1:K)*W(1:K,1:K), where the columns
!&gt;    of W(1:k,1:K) are the computed eigenvectors of the
!&gt;    K-by-K Rayleigh quotient. The columns of W(1:K,1:K)
!&gt;    are similarly structured: If IMEIG(i) == 0 then
!&gt;    X(:,1:K)*W(:,i) is an eigenvector, and if IMEIG(i)&gt;0
!&gt;    then X(:,1:K)*W(:,i)+sqrt(-1)*X(:,1:K)*W(:,i+1) and
!&gt;         X(:,1:K)*W(:,i)-sqrt(-1)*X(:,1:K)*W(:,i+1)
!&gt;    are the eigenvectors of LAMBDA(i), LAMBDA(i+1).
!&gt;    See the descriptions of REIG, IMEIG, X and W.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) N-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs.
!&gt;    If LAMBDA(i) is real, then
!&gt;       RES(i) = || A * Z(:,i) - LAMBDA(i)*Z(:,i))||_2.
!&gt;    If [LAMBDA(i), LAMBDA(i+1)] is a complex conjugate pair
!&gt;    then
!&gt;    RES(i)=RES(i+1) = || A * Z(:,i:i+1) - Z(:,i:i+1) *B||_F
!&gt;    where B = [ real(LAMBDA(i)) imag(LAMBDA(i)) ]
!&gt;              [-imag(LAMBDA(i)) real(LAMBDA(i)) ].
!&gt;    It holds that
!&gt;    RES(i)   = || A*ZC(:,i)   - LAMBDA(i)  *ZC(:,i)   ||_2
!&gt;    RES(i+1) = || A*ZC(:,i+1) - LAMBDA(i+1)*ZC(:,i+1) ||_2
!&gt;    where ZC(:,i)   =  Z(:,i) + sqrt(-1)*Z(:,i+1)
!&gt;          ZC(:,i+1) =  Z(:,i) - sqrt(-1)*Z(:,i+1)
!&gt;    See the description of REIG, IMEIG and Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) REAL(KIND=WP)  M-by-N array.
!&gt;    IF JOBF =='R', B(1:M,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:M,1;K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    See the descriptions of X, W, K.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= M
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>W</i></p>

<pre>!&gt;    W (workspace/output) REAL(KIND=WP) N-by-N array
!&gt;    On exit, W(1:K,1:K) contains the K computed
!&gt;    eigenvectors of the matrix Rayleigh quotient (real and
!&gt;    imaginary parts for each complex conjugate pair of the
!&gt;    eigenvalues). The Ritz vectors (returned in Z) are the
!&gt;    product of X (containing a POD basis for the input
!&gt;    matrix X) and W. See the descriptions of K, S, X and Z.
!&gt;    W is also used as a workspace to temporarily store the
!&gt;    left singular vectors of X.
!&gt;    </pre>
<p><i>LDW</i></p>

<pre>!&gt;    LDW (input) INTEGER, LDW &gt;= N
!&gt;    The leading dimension of the array W.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (workspace/output) REAL(KIND=WP) N-by-N array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by SGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>WORK</i></p>

<pre>!&gt;    WORK (workspace/output) REAL(KIND=WP) LWORK-by-1 array
!&gt;    On exit, WORK(1:N) contains the singular values of
!&gt;    X (for JOBS=='N') or column scaled X (JOBS=='S', 'C').
!&gt;    If WHTSVD==4, then WORK(N+1) and WORK(N+2) contain
!&gt;    scaling factor WORK(N+2)/WORK(N+1) used to scale X
!&gt;    and Y to avoid overflow in the SVD of X.
!&gt;    This may be of interest if the scaling option is off
!&gt;    and as many as possible smallest eigenvalues are
!&gt;    desired to the highest feasible accuracy.
!&gt;    If the call to SGEDMD is only workspace query, then
!&gt;    WORK(1) contains the minimal workspace length and
!&gt;    WORK(2) is the optimal workspace length. Hence, the
!&gt;    length of work is at least 2.
!&gt;    See the description of LWORK.
!&gt;    </pre>
<p><i>LWORK</i></p>

<pre>!&gt;    LWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector WORK.
!&gt;    LWORK is calculated as follows:
!&gt;    If WHTSVD == 1 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,4*N)).
!&gt;       If JOBZ == 'N'  then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,3*N)).
!&gt;       Here LWORK_SVD = MAX(1,3*N+M,5*N) is the minimal
!&gt;       workspace length of SGESVD.
!&gt;    If WHTSVD == 2 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,4*N))
!&gt;       If JOBZ == 'N', then
!&gt;       LWORK &gt;= MAX(2, N + LWORK_SVD, N+MAX(1,3*N))
!&gt;       Here LWORK_SVD = MAX(M, 5*N*N+4*N)+3*N*N is the
!&gt;       minimal workspace length of SGESDD.
!&gt;    If WHTSVD == 3 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,4*N))
!&gt;       If JOBZ == 'N', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,3*N))
!&gt;       Here LWORK_SVD = N+M+MAX(3*N+1,
!&gt;                       MAX(1,3*N+M,5*N),MAX(1,N))
!&gt;       is the minimal workspace length of SGESVDQ.
!&gt;    If WHTSVD == 4 ::
!&gt;       If JOBZ == 'V', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,4*N))
!&gt;       If JOBZ == 'N', then
!&gt;       LWORK &gt;= MAX(2, N+LWORK_SVD,N+MAX(1,3*N))
!&gt;       Here LWORK_SVD = MAX(7,2*M+N,6*N+2*N*N) is the
!&gt;       minimal workspace length of SGEJSV.
!&gt;    The above expressions are not simplified in order to
!&gt;    make the usage of WORK more transparent, and for
!&gt;    easier checking. In any case, LWORK &gt;= 2.
!&gt;    If on entry LWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M,N))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M+N-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M+3*N)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine sgedmdq (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobq, character, intent(in) jobt, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, real(kind=wp), dimension(ldf,*), intent(inout) f, integer, intent(in) ldf, real(kind=wp), dimension(ldx,*), intent(out) x, integer, intent(in) ldx, real(kind=wp), dimension(ldy,*), intent(out) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, real(kind=wp), dimension(*), intent(out) reig, real(kind=wp), dimension(*), intent(out) imeig, real(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, real(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, real(kind=wp), dimension(ldv,*), intent(out) v, integer, intent(in) ldv, real(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, real(kind=wp), dimension(*), intent(out) work, integer, intent(in) lwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>SGEDMDQ</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    SGEDMDQ computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices, using a QR factorization
!&gt;    based compression of the data. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, SGEDMDQ computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, SGEDMDQ returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office.
!&gt;    </pre> <p><b>Distribution Statement A:</b></p> 

<pre>!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix. The data snapshots are the columns
!&gt;    of F. The leading N-1 columns of F are denoted X and the
!&gt;    trailing N-1 columns are denoted Y.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Z*V, where Z
!&gt;           is orthonormal and V contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of F, V, Z.
!&gt;    'Q' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Q*Z, where Z
!&gt;           contains the eigenvectors of the compression of the
!&gt;           underlying discretized operator onto the span of
!&gt;           the data snapshots. See the descriptions of F, V, Z.
!&gt;           Q is from the initial QR factorization.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will
!&gt;           be computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;    JOBQ (input) CHARACTER*1
!&gt;    Specifies whether to explicitly compute and return the
!&gt;    orthogonal matrix from the QR factorization.
!&gt;    'Q' :: The matrix Q of the QR factorization of the data
!&gt;           snapshot matrix is computed and stored in the
!&gt;           array F. See the description of F.
!&gt;    'N' :: The matrix Q is not explicitly computed.
!&gt;    </pre>
<p><i>JOBT</i></p>

<pre>!&gt;    JOBT (input) CHARACTER*1
!&gt;    Specifies whether to return the upper triangular factor
!&gt;    from the QR factorization.
!&gt;    'R' :: The matrix R of the QR factorization of the data
!&gt;           snapshot matrix F is returned in the array Y.
!&gt;           See the description of Y and Further details.
!&gt;    'N' :: The matrix R is not returned.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    To be useful on exit, this option needs JOBQ='Q'.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: SGESVD (the QR SVD algorithm)
!&gt;    2 :: SGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: SGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: SGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M &gt;= 0
!&gt;    The state space dimension (the number of rows of F)
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshots from a single trajectory,
!&gt;    taken at equidistant discrete times. This is the
!&gt;    number of columns of F.
!&gt;    </pre>
<p><i>F</i></p>

<pre>!&gt;    F (input/output) REAL(KIND=WP) M-by-N array
!&gt;    &gt; On entry,
!&gt;    the columns of F are the sequence of data snapshots
!&gt;    from a single trajectory, taken at equidistant discrete
!&gt;    times. It is assumed that the column norms of F are
!&gt;    in the range of the normalized floating point numbers.
!&gt;    &lt; On exit,
!&gt;    If JOBQ == 'Q', the array F contains the orthogonal
!&gt;    matrix/factor of the QR factorization of the initial
!&gt;    data snapshots matrix F. See the description of JOBQ.
!&gt;    If JOBQ == 'N', the entries in F strictly below the main
!&gt;    diagonal contain, column-wise, the information on the
!&gt;    Householder vectors, as returned by SGEQRF. The
!&gt;    remaining information to restore the orthogonal matrix
!&gt;    of the initial QR factorization is stored in WORK(1:N).
!&gt;    See the description of WORK.
!&gt;    </pre>
<p><i>LDF</i></p>

<pre>!&gt;    LDF (input) INTEGER, LDF &gt;= M
!&gt;    The leading dimension of the array F.
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (workspace/output) REAL(KIND=WP) MIN(M,N)-by-(N-1) array
!&gt;    X is used as workspace to hold representations of the
!&gt;    leading N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit, the leading K columns of X contain the leading
!&gt;    K left singular vectors of the above described content
!&gt;    of X. To lift them to the space of the left singular
!&gt;    vectors U(:,1:K)of the input data, pre-multiply with the
!&gt;    Q factor from the initial QR factorization.
!&gt;    See the descriptions of F, K, V  and Z.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= N
!&gt;    The leading dimension of the array X
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (workspace/output) REAL(KIND=WP) MIN(M,N)-by-(N-1) array
!&gt;    Y is used as workspace to hold representations of the
!&gt;    trailing N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit,
!&gt;    If JOBT == 'R', Y contains the MIN(M,N)-by-N upper
!&gt;    triangular factor from the QR factorization of the data
!&gt;    snapshot matrix F.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= N
!&gt;    The leading dimension of the array Y
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N-1 :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the description of K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the SVD/POD basis for the leading N-1
!&gt;    data snapshots (columns of F) and the number of the
!&gt;    computed Ritz pairs. The value of K is determined
!&gt;    according to the rule set by the parameters NRNK and
!&gt;    TOL. See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>REIG</i></p>

<pre>!&gt;    REIG (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    The leading K (K&lt;=N) entries of REIG contain
!&gt;    the real parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    See the descriptions of K, IMEIG, Z.
!&gt;    </pre>
<p><i>IMEIG</i></p>

<pre>!&gt;    IMEIG (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    The leading K (K&lt;N) entries of REIG contain
!&gt;    the imaginary parts of the computed eigenvalues
!&gt;    REIG(1:K) + sqrt(-1)*IMEIG(1:K).
!&gt;    The eigenvalues are determined as follows:
!&gt;    If IMEIG(i) == 0, then the corresponding eigenvalue is
!&gt;    real, LAMBDA(i) = REIG(i).
!&gt;    If IMEIG(i)&gt;0, then the corresponding complex
!&gt;    conjugate pair of eigenvalues reads
!&gt;    LAMBDA(i)   = REIG(i) + sqrt(-1)*IMAG(i)
!&gt;    LAMBDA(i+1) = REIG(i) - sqrt(-1)*IMAG(i)
!&gt;    That is, complex conjugate pairs have consecutive
!&gt;    indices (i,i+1), with the positive imaginary part
!&gt;    listed first.
!&gt;    See the descriptions of K, REIG, Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) REAL(KIND=WP)  M-by-(N-1) array
!&gt;    If JOBZ =='V' then
!&gt;       Z contains real Ritz vectors as follows:
!&gt;       If IMEIG(i)=0, then Z(:,i) is an eigenvector of
!&gt;       the i-th Ritz value.
!&gt;       If IMEIG(i) &gt; 0 (and IMEIG(i+1) &lt; 0) then
!&gt;       [Z(:,i) Z(:,i+1)] span an invariant subspace and
!&gt;       the Ritz values extracted from this subspace are
!&gt;       REIG(i) + sqrt(-1)*IMEIG(i) and
!&gt;       REIG(i) - sqrt(-1)*IMEIG(i).
!&gt;       The corresponding eigenvectors are
!&gt;       Z(:,i) + sqrt(-1)*Z(:,i+1) and
!&gt;       Z(:,i) - sqrt(-1)*Z(:,i+1), respectively.
!&gt;    If JOBZ == 'F', then the above descriptions hold for
!&gt;    the columns of Z*V, where the columns of V are the
!&gt;    eigenvectors of the K-by-K Rayleigh quotient, and Z is
!&gt;    orthonormal. The columns of V are similarly structured:
!&gt;    If IMEIG(i) == 0 then Z*V(:,i) is an eigenvector, and if
!&gt;    IMEIG(i) &gt; 0 then Z*V(:,i)+sqrt(-1)*Z*V(:,i+1) and
!&gt;                      Z*V(:,i)-sqrt(-1)*Z*V(:,i+1)
!&gt;    are the eigenvectors of LAMBDA(i), LAMBDA(i+1).
!&gt;    See the descriptions of REIG, IMEIG, X and V.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs.
!&gt;    If LAMBDA(i) is real, then
!&gt;       RES(i) = || A * Z(:,i) - LAMBDA(i)*Z(:,i))||_2.
!&gt;    If [LAMBDA(i), LAMBDA(i+1)] is a complex conjugate pair
!&gt;    then
!&gt;    RES(i)=RES(i+1) = || A * Z(:,i:i+1) - Z(:,i:i+1) *B||_F
!&gt;    where B = [ real(LAMBDA(i)) imag(LAMBDA(i)) ]
!&gt;              [-imag(LAMBDA(i)) real(LAMBDA(i)) ].
!&gt;    It holds that
!&gt;    RES(i)   = || A*ZC(:,i)   - LAMBDA(i)  *ZC(:,i)   ||_2
!&gt;    RES(i+1) = || A*ZC(:,i+1) - LAMBDA(i+1)*ZC(:,i+1) ||_2
!&gt;    where ZC(:,i)   =  Z(:,i) + sqrt(-1)*Z(:,i+1)
!&gt;          ZC(:,i+1) =  Z(:,i) - sqrt(-1)*Z(:,i+1)
!&gt;    See the description of Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) REAL(KIND=WP)  MIN(M,N)-by-(N-1) array.
!&gt;    IF JOBF =='R', B(1:N,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:N,1;K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    In both cases, the content of B can be lifted to the
!&gt;    original dimension of the input data by pre-multiplying
!&gt;    with the Q factor from the initial QR factorization.
!&gt;    Here A denotes a compression of the underlying operator.
!&gt;    See the descriptions of F and X.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= MIN(M,N)
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>V</i></p>

<pre>!&gt;    V (workspace/output) REAL(KIND=WP) (N-1)-by-(N-1) array
!&gt;    On exit, V(1:K,1:K) contains the K eigenvectors of
!&gt;    the Rayleigh quotient. The eigenvectors of a complex
!&gt;    conjugate pair of eigenvalues are returned in real form
!&gt;    as explained in the description of Z. The Ritz vectors
!&gt;    (returned in Z) are the product of X and V; see
!&gt;    the descriptions of X and Z.
!&gt;    </pre>
<p><i>LDV</i></p>

<pre>!&gt;    LDV (input) INTEGER, LDV &gt;= N-1
!&gt;    The leading dimension of the array V.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (output) REAL(KIND=WP) (N-1)-by-(N-1) array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by SGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N-1
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>WORK</i></p>

<pre>!&gt;    WORK (workspace/output) REAL(KIND=WP) LWORK-by-1 array
!&gt;    On exit,
!&gt;    WORK(1:MIN(M,N)) contains the scalar factors of the
!&gt;    elementary reflectors as returned by SGEQRF of the
!&gt;    M-by-N input matrix F.
!&gt;    WORK(MIN(M,N)+1:MIN(M,N)+N-1) contains the singular values of
!&gt;    the input submatrix F(1:M,1:N-1).
!&gt;    If the call to SGEDMDQ is only workspace query, then
!&gt;    WORK(1) contains the minimal workspace length and
!&gt;    WORK(2) is the optimal workspace length. Hence, the
!&gt;    length of work is at least 2.
!&gt;    See the description of LWORK.
!&gt;    </pre>
<p><i>LWORK</i></p>

<pre>!&gt;    LWORK (input) INTEGER
!&gt;    The minimal length of the  workspace vector WORK.
!&gt;    LWORK is calculated as follows:
!&gt;    Let MLWQR  = N (minimal workspace for SGEQRF[M,N])
!&gt;        MLWDMD = minimal workspace for SGEDMD (see the
!&gt;                 description of LWORK in SGEDMD) for
!&gt;                 snapshots of dimensions MIN(M,N)-by-(N-1)
!&gt;        MLWMQR = N (minimal workspace for
!&gt;                   SORMQR['L','N',M,N,N])
!&gt;        MLWGQR = N (minimal workspace for SORGQR[M,N,N])
!&gt;    Then
!&gt;    LWORK = MAX(N+MLWQR, N+MLWDMD)
!&gt;    is updated as follows:
!&gt;       if   JOBZ == 'V' or JOBZ == 'F' THEN
!&gt;            LWORK = MAX( LWORK,MIN(M,N)+N-1 +MLWMQR )
!&gt;       if   JOBQ == 'Q' THEN
!&gt;            LWORK = MAX( LWORK,MIN(M,N)+N-1+MLWGQR)
!&gt;    If on entry LWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    Let M1=MIN(M,N), N1=N-1. Then
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M1,N1))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M1+N1-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M1+3*N1)
!&gt;    If on entry LIWORK = -1, then a worskpace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine zgedmd (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, complex(kind=wp), dimension(ldx,*), intent(inout) x, integer, intent(in) ldx, complex(kind=wp), dimension(ldy,*), intent(inout) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, complex(kind=wp), dimension(*), intent(out) eigs, complex(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, complex(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, complex(kind=wp), dimension(ldw,*), intent(out) w, integer, intent(in) ldw, complex(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, complex(kind=wp), dimension(*), intent(out) zwork, integer, intent(in) lzwork, real(kind=wp), dimension(*), intent(out) rwork, integer, intent(in) lrwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>ZGEDMD</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    ZGEDMD computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, ZGEDMD computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, ZGEDMD returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office
!&gt;    </pre> <p><b>Distribution Statement A:</b></p> 

<pre>!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product X(:,1:K)*W, where X
!&gt;           contains a POD basis (leading left singular vectors
!&gt;           of the data matrix X) and W contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of K, X, W, Z.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will be
!&gt;           computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: ZGESVD (the QR SVD algorithm)
!&gt;    2 :: ZGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: ZGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: ZGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M&gt;= 0
!&gt;    The state space dimension (the row dimension of X, Y).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshot pairs
!&gt;    (the number of columns of X and Y).
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (input/output) COMPLEX(KIND=WP) M-by-N array
!&gt;    &gt; On entry, X contains the data snapshot matrix X. It is
!&gt;    assumed that the column norms of X are in the range of
!&gt;    the normalized floating point numbers.
!&gt;    &lt; On exit, the leading K columns of X contain a POD basis,
!&gt;    i.e. the leading K left singular vectors of the input
!&gt;    data matrix X, U(:,1:K). All N columns of X contain all
!&gt;    left singular vectors of the input matrix X.
!&gt;    See the descriptions of K, Z and W.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= M
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (input/workspace/output) COMPLEX(KIND=WP) M-by-N array
!&gt;    &gt; On entry, Y contains the data snapshot matrix Y
!&gt;    &lt; On exit,
!&gt;    If JOBR == 'R', the leading K columns of Y  contain
!&gt;    the residual vectors for the computed Ritz pairs.
!&gt;    See the description of RES.
!&gt;    If JOBR == 'N', Y contains the original input data,
!&gt;                    scaled according to the value of JOBS.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= M
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the descriptions of TOL and  K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the POD basis for the data snapshot
!&gt;    matrix X and the number of the computed Ritz pairs.
!&gt;    The value of K is determined according to the rule set
!&gt;    by the parameters NRNK and TOL.
!&gt;    See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>EIGS</i></p>

<pre>!&gt;    EIGS (output) COMPLEX(KIND=WP) N-by-1 array
!&gt;    The leading K (K&lt;=N) entries of EIGS contain
!&gt;    the computed eigenvalues (Ritz values).
!&gt;    See the descriptions of K, and Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) COMPLEX(KIND=WP)  M-by-N array
!&gt;    If JOBZ =='V' then Z contains the  Ritz vectors.  Z(:,i)
!&gt;    is an eigenvector of the i-th Ritz value; ||Z(:,i)||_2=1.
!&gt;    If JOBZ == 'F', then the Z(:,i)'s are given implicitly as
!&gt;    the columns of X(:,1:K)*W(1:K,1:K), i.e. X(:,1:K)*W(:,i)
!&gt;    is an eigenvector corresponding to EIGS(i). The columns
!&gt;    of W(1:k,1:K) are the computed eigenvectors of the
!&gt;    K-by-K Rayleigh quotient.
!&gt;    See the descriptions of EIGS, X and W.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) N-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs,
!&gt;    RES(i) = || A * Z(:,i) - EIGS(i)*Z(:,i))||_2.
!&gt;    See the description of EIGS and Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) COMPLEX(KIND=WP)  M-by-N array.
!&gt;    IF JOBF =='R', B(1:M,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:M,1:K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    See the descriptions of X, W, K.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= M
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>W</i></p>

<pre>!&gt;    W (workspace/output) COMPLEX(KIND=WP) N-by-N array
!&gt;    On exit, W(1:K,1:K) contains the K computed
!&gt;    eigenvectors of the matrix Rayleigh quotient.
!&gt;    The Ritz vectors (returned in Z) are the
!&gt;    product of X (containing a POD basis for the input
!&gt;    matrix X) and W. See the descriptions of K, S, X and Z.
!&gt;    W is also used as a workspace to temporarily store the
!&gt;    right singular vectors of X.
!&gt;    </pre>
<p><i>LDW</i></p>

<pre>!&gt;    LDW (input) INTEGER, LDW &gt;= N
!&gt;    The leading dimension of the array W.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (workspace/output) COMPLEX(KIND=WP) N-by-N array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by ZGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>ZWORK</i></p>

<pre>!&gt;    ZWORK (workspace/output) COMPLEX(KIND=WP) LZWORK-by-1 array
!&gt;    ZWORK is used as complex workspace in the complex SVD, as
!&gt;    specified by WHTSVD (1,2, 3 or 4) and for ZGEEV for computing
!&gt;    the eigenvalues of a Rayleigh quotient.
!&gt;    If the call to ZGEDMD is only workspace query, then
!&gt;    ZWORK(1) contains the minimal complex workspace length and
!&gt;    ZWORK(2) is the optimal complex workspace length.
!&gt;    Hence, the length of work is at least 2.
!&gt;    See the description of LZWORK.
!&gt;    </pre>
<p><i>LZWORK</i></p>

<pre>!&gt;    LZWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector ZWORK.
!&gt;    LZWORK is calculated as MAX(LZWORK_SVD, LZWORK_ZGEEV),
!&gt;    where LZWORK_ZGEEV = MAX( 1, 2*N )  and the minimal
!&gt;    LZWORK_SVD is calculated as follows
!&gt;    If WHTSVD == 1 :: ZGESVD ::
!&gt;       LZWORK_SVD = MAX(1,2*MIN(M,N)+MAX(M,N))
!&gt;    If WHTSVD == 2 :: ZGESDD ::
!&gt;       LZWORK_SVD = 2*MIN(M,N)*MIN(M,N)+2*MIN(M,N)+MAX(M,N)
!&gt;    If WHTSVD == 3 :: ZGESVDQ ::
!&gt;       LZWORK_SVD = obtainable by a query
!&gt;    If WHTSVD == 4 :: ZGEJSV ::
!&gt;       LZWORK_SVD = obtainable by a query
!&gt;    If on entry LZWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths and returns them in
!&gt;    LZWORK(1) and LZWORK(2), respectively.
!&gt;    </pre>
<p><i>RWORK</i></p>

<pre>!&gt;    RWORK (workspace/output) REAL(KIND=WP) LRWORK-by-1 array
!&gt;    On exit, RWORK(1:N) contains the singular values of
!&gt;    X (for JOBS=='N') or column scaled X (JOBS=='S', 'C').
!&gt;    If WHTSVD==4, then RWORK(N+1) and RWORK(N+2) contain
!&gt;    scaling factor RWORK(N+2)/RWORK(N+1) used to scale X
!&gt;    and Y to avoid overflow in the SVD of X.
!&gt;    This may be of interest if the scaling option is off
!&gt;    and as many as possible smallest eigenvalues are
!&gt;    desired to the highest feasible accuracy.
!&gt;    If the call to ZGEDMD is only workspace query, then
!&gt;    RWORK(1) contains the minimal workspace length.
!&gt;    See the description of LRWORK.
!&gt;    </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;    LRWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector RWORK.
!&gt;    LRWORK is calculated as follows:
!&gt;    LRWORK = MAX(1, N+LRWORK_SVD,N+LRWORK_ZGEEV), where
!&gt;    LRWORK_ZGEEV = MAX(1,2*N) and RWORK_SVD is the real workspace
!&gt;    for the SVD subroutine determined by the input parameter
!&gt;    WHTSVD.
!&gt;    If WHTSVD == 1 :: ZGESVD ::
!&gt;       LRWORK_SVD = 5*MIN(M,N)
!&gt;    If WHTSVD == 2 :: ZGESDD ::
!&gt;       LRWORK_SVD =  MAX(5*MIN(M,N)*MIN(M,N)+7*MIN(M,N),
!&gt;       2*MAX(M,N)*MIN(M,N)+2*MIN(M,N)*MIN(M,N)+MIN(M,N) ) )
!&gt;    If WHTSVD == 3 :: ZGESVDQ ::
!&gt;       LRWORK_SVD = obtainable by a query
!&gt;    If WHTSVD == 4 :: ZGEJSV ::
!&gt;       LRWORK_SVD = obtainable by a query
!&gt;    If on entry LRWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    real workspace length and returns it in RWORK(1).
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M,N))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M+N-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M+3*N)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for  ZWORK, RWORK and
!&gt;    IWORK. See the descriptions of ZWORK, RWORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h3>subroutine zgedmdq (character, intent(in) jobs, character, intent(in) jobz, character, intent(in) jobr, character, intent(in) jobq, character, intent(in) jobt, character, intent(in) jobf, integer, intent(in) whtsvd, integer, intent(in) m, integer, intent(in) n, complex(kind=wp), dimension(ldf,*), intent(inout) f, integer, intent(in) ldf, complex(kind=wp), dimension(ldx,*), intent(out) x, integer, intent(in) ldx, complex(kind=wp), dimension(ldy,*), intent(out) y, integer, intent(in) ldy, integer, intent(in) nrnk, real(kind=wp), intent(in) tol, integer, intent(out) k, complex(kind=wp), dimension(*), intent(out) eigs, complex(kind=wp), dimension(ldz,*), intent(out) z, integer, intent(in) ldz, real(kind=wp), dimension(*), intent(out) res, complex(kind=wp), dimension(ldb,*), intent(out) b, integer, intent(in) ldb, complex(kind=wp), dimension(ldv,*), intent(out) v, integer, intent(in) ldv, complex(kind=wp), dimension(lds,*), intent(out) s, integer, intent(in) lds, complex(kind=wp), dimension(*), intent(out) zwork, integer, intent(in) lzwork, real(kind=wp), dimension(*), intent(out) work, integer, intent(in) lwork, integer, dimension(*), intent(out) iwork, integer, intent(in) liwork, integer, intent(out) info)</h3>
<p><b>ZGEDMDQ</b> computes the Dynamic Mode Decomposition (DMD) for a pair of data snapshot matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;    ZGEDMDQ computes the Dynamic Mode Decomposition (DMD) for
!&gt;    a pair of data snapshot matrices, using a QR factorization
!&gt;    based compression of the data. For the input matrices
!&gt;    X and Y such that Y = A*X with an unaccessible matrix
!&gt;    A, ZGEDMDQ computes a certain number of Ritz pairs of A using
!&gt;    the standard Rayleigh-Ritz extraction from a subspace of
!&gt;    range(X) that is determined using the leading left singular
!&gt;    vectors of X. Optionally, ZGEDMDQ returns the residuals
!&gt;    of the computed Ritz pairs, the information needed for
!&gt;    a refinement of the Ritz vectors, or the eigenvectors of
!&gt;    the Exact DMD.
!&gt;    For further details see the references listed
!&gt;    below. For more details of the implementation see [3].
!&gt;    </pre> <p><b>References:</b></p> 

<pre>!&gt;    [1] P. Schmid: Dynamic mode decomposition of numerical
!&gt;        and experimental data,
!&gt;        Journal of Fluid Mechanics 656, 5-28, 2010.
!&gt;    [2] Z. Drmac, I. Mezic, R. Mohr: Data driven modal
!&gt;        decompositions: analysis and enhancements,
!&gt;        SIAM J. on Sci. Comp. 40 (4), A2253-A2285, 2018.
!&gt;    [3] Z. Drmac: A LAPACK implementation of the Dynamic
!&gt;        Mode Decomposition I. Technical report. AIMDyn Inc.
!&gt;        and LAPACK Working Note 298.
!&gt;    [4] J. Tu, C. W. Rowley, D. M. Luchtenburg, S. L.
!&gt;        Brunton, N. Kutz: On Dynamic Mode Decomposition:
!&gt;        Theory and Applications, Journal of Computational
!&gt;        Dynamics 1(2), 391 -421, 2014.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Developed and coded by Zlatko Drmac, Faculty of Science,
!&gt;    University of Zagreb;  drmac@math.hr
!&gt;    In cooperation with
!&gt;    AIMdyn Inc., Santa Barbara, CA.
!&gt;    and supported by
!&gt;    - DARPA SBIR project  Contract No: W31P4Q-21-C-0007
!&gt;    - DARPA PAI project  Contract No: HR0011-18-9-0033
!&gt;    - DARPA MoDyL project 
!&gt;    Contract No: HR0011-16-C-0116
!&gt;    Any opinions, findings and conclusions or recommendations
!&gt;    expressed in this material are those of the author and
!&gt;    do not necessarily reflect the views of the DARPA SBIR
!&gt;    Program Office.
!&gt;    </pre> <p><b>Developed and supported by:</b></p> 

<pre>!&gt;    Distribution Statement A:
!&gt;    Approved for Public Release, Distribution Unlimited.
!&gt;    Cleared by DARPA on September 29, 2022
!&gt;    </pre> <p><b>Parameters</b></p>
<p><i>JOBS</i></p>
<pre>!&gt;    JOBS (input) CHARACTER*1
!&gt;    Determines whether the initial data snapshots are scaled
!&gt;    by a diagonal matrix. The data snapshots are the columns
!&gt;    of F. The leading N-1 columns of F are denoted X and the
!&gt;    trailing N-1 columns are denoted Y.
!&gt;    'S' :: The data snapshots matrices X and Y are multiplied
!&gt;           with a diagonal matrix D so that X*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'C' :: The snapshots are scaled as with the 'S' option.
!&gt;           If it is found that an i-th column of X is zero
!&gt;           vector and the corresponding i-th column of Y is
!&gt;           non-zero, then the i-th column of Y is set to
!&gt;           zero and a warning flag is raised.
!&gt;    'Y' :: The data snapshots matrices X and Y are multiplied
!&gt;           by a diagonal matrix D so that Y*D has unit
!&gt;           nonzero columns (in the Euclidean 2-norm)
!&gt;    'N' :: No data scaling.
!&gt;    </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;    JOBZ (input) CHARACTER*1
!&gt;    Determines whether the eigenvectors (Koopman modes) will
!&gt;    be computed.
!&gt;    'V' :: The eigenvectors (Koopman modes) will be computed
!&gt;           and returned in the matrix Z.
!&gt;           See the description of Z.
!&gt;    'F' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Z*V, where Z
!&gt;           is orthonormal and V contains the eigenvectors
!&gt;           of the corresponding Rayleigh quotient.
!&gt;           See the descriptions of F, V, Z.
!&gt;    'Q' :: The eigenvectors (Koopman modes) will be returned
!&gt;           in factored form as the product Q*Z, where Z
!&gt;           contains the eigenvectors of the compression of the
!&gt;           underlying discretized operator onto the span of
!&gt;           the data snapshots. See the descriptions of F, V, Z.
!&gt;           Q is from the initial QR factorization.
!&gt;    'N' :: The eigenvectors are not computed.
!&gt;    </pre>
<p><i>JOBR</i></p>

<pre>!&gt;    JOBR (input) CHARACTER*1
!&gt;    Determines whether to compute the residuals.
!&gt;    'R' :: The residuals for the computed eigenpairs will
!&gt;           be computed and stored in the array RES.
!&gt;           See the description of RES.
!&gt;           For this option to be legal, JOBZ must be 'V'.
!&gt;    'N' :: The residuals are not computed.
!&gt;    </pre>
<p><i>JOBQ</i></p>

<pre>!&gt;    JOBQ (input) CHARACTER*1
!&gt;    Specifies whether to explicitly compute and return the
!&gt;    unitary matrix from the QR factorization.
!&gt;    'Q' :: The matrix Q of the QR factorization of the data
!&gt;           snapshot matrix is computed and stored in the
!&gt;           array F. See the description of F.
!&gt;    'N' :: The matrix Q is not explicitly computed.
!&gt;    </pre>
<p><i>JOBT</i></p>

<pre>!&gt;    JOBT (input) CHARACTER*1
!&gt;    Specifies whether to return the upper triangular factor
!&gt;    from the QR factorization.
!&gt;    'R' :: The matrix R of the QR factorization of the data
!&gt;           snapshot matrix F is returned in the array Y.
!&gt;           See the description of Y and Further details.
!&gt;    'N' :: The matrix R is not returned.
!&gt;    </pre>
<p><i>JOBF</i></p>

<pre>!&gt;    JOBF (input) CHARACTER*1
!&gt;    Specifies whether to store information needed for post-
!&gt;    processing (e.g. computing refined Ritz vectors)
!&gt;    'R' :: The matrix needed for the refinement of the Ritz
!&gt;           vectors is computed and stored in the array B.
!&gt;           See the description of B.
!&gt;    'E' :: The unscaled eigenvectors of the Exact DMD are
!&gt;           computed and returned in the array B. See the
!&gt;           description of B.
!&gt;    'N' :: No eigenvector refinement data is computed.
!&gt;    To be useful on exit, this option needs JOBQ='Q'.
!&gt;    </pre>
<p><i>WHTSVD</i></p>

<pre>!&gt;    WHTSVD (input) INTEGER, WHSTVD in { 1, 2, 3, 4 }
!&gt;    Allows for a selection of the SVD algorithm from the
!&gt;    LAPACK library.
!&gt;    1 :: ZGESVD (the QR SVD algorithm)
!&gt;    2 :: ZGESDD (the Divide and Conquer algorithm; if enough
!&gt;         workspace available, this is the fastest option)
!&gt;    3 :: ZGESVDQ (the preconditioned QR SVD  ; this and 4
!&gt;         are the most accurate options)
!&gt;    4 :: ZGEJSV (the preconditioned Jacobi SVD; this and 3
!&gt;         are the most accurate options)
!&gt;    For the four methods above, a significant difference in
!&gt;    the accuracy of small singular values is possible if
!&gt;    the snapshots vary in norm so that X is severely
!&gt;    ill-conditioned. If small (smaller than EPS*||X||)
!&gt;    singular values are of interest and JOBS=='N',  then
!&gt;    the options (3, 4) give the most accurate results, where
!&gt;    the option 4 is slightly better and with stronger
!&gt;    theoretical background.
!&gt;    If JOBS=='S', i.e. the columns of X will be normalized,
!&gt;    then all methods give nearly equally accurate results.
!&gt;    </pre>
<p><i>M</i></p>

<pre>!&gt;    M (input) INTEGER, M &gt;= 0
!&gt;    The state space dimension (the number of rows of F).
!&gt;    </pre>
<p><i>N</i></p>

<pre>!&gt;    N (input) INTEGER, 0 &lt;= N &lt;= M
!&gt;    The number of data snapshots from a single trajectory,
!&gt;    taken at equidistant discrete times. This is the
!&gt;    number of columns of F.
!&gt;    </pre>
<p><i>F</i></p>

<pre>!&gt;    F (input/output) COMPLEX(KIND=WP) M-by-N array
!&gt;    &gt; On entry,
!&gt;    the columns of F are the sequence of data snapshots
!&gt;    from a single trajectory, taken at equidistant discrete
!&gt;    times. It is assumed that the column norms of F are
!&gt;    in the range of the normalized floating point numbers.
!&gt;    &lt; On exit,
!&gt;    If JOBQ == 'Q', the array F contains the orthogonal
!&gt;    matrix/factor of the QR factorization of the initial
!&gt;    data snapshots matrix F. See the description of JOBQ.
!&gt;    If JOBQ == 'N', the entries in F strictly below the main
!&gt;    diagonal contain, column-wise, the information on the
!&gt;    Householder vectors, as returned by ZGEQRF. The
!&gt;    remaining information to restore the orthogonal matrix
!&gt;    of the initial QR factorization is stored in ZWORK(1:MIN(M,N)).
!&gt;    See the description of ZWORK.
!&gt;    </pre>
<p><i>LDF</i></p>

<pre>!&gt;    LDF (input) INTEGER, LDF &gt;= M
!&gt;    The leading dimension of the array F.
!&gt;    </pre>
<p><i>X</i></p>

<pre>!&gt;    X (workspace/output) COMPLEX(KIND=WP) MIN(M,N)-by-(N-1) array
!&gt;    X is used as workspace to hold representations of the
!&gt;    leading N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit, the leading K columns of X contain the leading
!&gt;    K left singular vectors of the above described content
!&gt;    of X. To lift them to the space of the left singular
!&gt;    vectors U(:,1:K) of the input data, pre-multiply with the
!&gt;    Q factor from the initial QR factorization.
!&gt;    See the descriptions of F, K, V  and Z.
!&gt;    </pre>
<p><i>LDX</i></p>

<pre>!&gt;    LDX (input) INTEGER, LDX &gt;= N
!&gt;    The leading dimension of the array X.
!&gt;    </pre>
<p><i>Y</i></p>

<pre>!&gt;    Y (workspace/output) COMPLEX(KIND=WP) MIN(M,N)-by-(N) array
!&gt;    Y is used as workspace to hold representations of the
!&gt;    trailing N-1 snapshots in the orthonormal basis computed
!&gt;    in the QR factorization of F.
!&gt;    On exit,
!&gt;    If JOBT == 'R', Y contains the MIN(M,N)-by-N upper
!&gt;    triangular factor from the QR factorization of the data
!&gt;    snapshot matrix F.
!&gt;    </pre>
<p><i>LDY</i></p>

<pre>!&gt;    LDY (input) INTEGER , LDY &gt;= N
!&gt;    The leading dimension of the array Y.
!&gt;    </pre>
<p><i>NRNK</i></p>

<pre>!&gt;    NRNK (input) INTEGER
!&gt;    Determines the mode how to compute the numerical rank,
!&gt;    i.e. how to truncate small singular values of the input
!&gt;    matrix X. On input, if
!&gt;    NRNK = -1 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(1)
!&gt;                 This option is recommended.
!&gt;    NRNK = -2 :: i-th singular value sigma(i) is truncated
!&gt;                 if sigma(i) &lt;= TOL*sigma(i-1)
!&gt;                 This option is included for R&amp;D purposes.
!&gt;                 It requires highly accurate SVD, which
!&gt;                 may not be feasible.
!&gt;    The numerical rank can be enforced by using positive
!&gt;    value of NRNK as follows:
!&gt;    0 &lt; NRNK &lt;= N-1 :: at most NRNK largest singular values
!&gt;    will be used. If the number of the computed nonzero
!&gt;    singular values is less than NRNK, then only those
!&gt;    nonzero values will be used and the actually used
!&gt;    dimension is less than NRNK. The actual number of
!&gt;    the nonzero singular values is returned in the variable
!&gt;    K. See the description of K.
!&gt;    </pre>
<p><i>TOL</i></p>

<pre>!&gt;    TOL (input) REAL(KIND=WP), 0 &lt;= TOL &lt; 1
!&gt;    The tolerance for truncating small singular values.
!&gt;    See the description of NRNK.
!&gt;    </pre>
<p><i>K</i></p>

<pre>!&gt;    K (output) INTEGER,  0 &lt;= K &lt;= N
!&gt;    The dimension of the SVD/POD basis for the leading N-1
!&gt;    data snapshots (columns of F) and the number of the
!&gt;    computed Ritz pairs. The value of K is determined
!&gt;    according to the rule set by the parameters NRNK and
!&gt;    TOL. See the descriptions of NRNK and TOL.
!&gt;    </pre>
<p><i>EIGS</i></p>

<pre>!&gt;    EIGS (output) COMPLEX(KIND=WP) (N-1)-by-1 array
!&gt;    The leading K (K&lt;=N-1) entries of EIGS contain
!&gt;    the computed eigenvalues (Ritz values).
!&gt;    See the descriptions of K, and Z.
!&gt;    </pre>
<p><i>Z</i></p>

<pre>!&gt;    Z (workspace/output) COMPLEX(KIND=WP)  M-by-(N-1) array
!&gt;    If JOBZ =='V' then Z contains the Ritz vectors. Z(:,i)
!&gt;    is an eigenvector of the i-th Ritz value; ||Z(:,i)||_2=1.
!&gt;    If JOBZ == 'F', then the Z(:,i)'s are given implicitly as
!&gt;    Z*V, where Z contains orthonormal matrix (the product of
!&gt;    Q from the initial QR factorization and the SVD/POD_basis
!&gt;    returned by ZGEDMD in X) and the second factor (the
!&gt;    eigenvectors of the Rayleigh quotient) is in the array V,
!&gt;    as returned by ZGEDMD. That is,  X(:,1:K)*V(:,i)
!&gt;    is an eigenvector corresponding to EIGS(i). The columns
!&gt;    of V(1:K,1:K) are the computed eigenvectors of the
!&gt;    K-by-K Rayleigh quotient.
!&gt;    See the descriptions of EIGS, X and V.
!&gt;    </pre>
<p><i>LDZ</i></p>

<pre>!&gt;    LDZ (input) INTEGER , LDZ &gt;= M
!&gt;    The leading dimension of the array Z.
!&gt;    </pre>
<p><i>RES</i></p>

<pre>!&gt;    RES (output) REAL(KIND=WP) (N-1)-by-1 array
!&gt;    RES(1:K) contains the residuals for the K computed
!&gt;    Ritz pairs,
!&gt;    RES(i) = || A * Z(:,i) - EIGS(i)*Z(:,i))||_2.
!&gt;    See the description of EIGS and Z.
!&gt;    </pre>
<p><i>B</i></p>

<pre>!&gt;    B (output) COMPLEX(KIND=WP)  MIN(M,N)-by-(N-1) array.
!&gt;    IF JOBF =='R', B(1:N,1:K) contains A*U(:,1:K), and can
!&gt;    be used for computing the refined vectors; see further
!&gt;    details in the provided references.
!&gt;    If JOBF == 'E', B(1:N,1;K) contains
!&gt;    A*U(:,1:K)*W(1:K,1:K), which are the vectors from the
!&gt;    Exact DMD, up to scaling by the inverse eigenvalues.
!&gt;    In both cases, the content of B can be lifted to the
!&gt;    original dimension of the input data by pre-multiplying
!&gt;    with the Q factor from the initial QR factorization.
!&gt;    Here A denotes a compression of the underlying operator.
!&gt;    See the descriptions of F and X.
!&gt;    If JOBF =='N', then B is not referenced.
!&gt;    </pre>
<p><i>LDB</i></p>

<pre>!&gt;    LDB (input) INTEGER, LDB &gt;= MIN(M,N)
!&gt;    The leading dimension of the array B.
!&gt;    </pre>
<p><i>V</i></p>

<pre>!&gt;    V (workspace/output) COMPLEX(KIND=WP) (N-1)-by-(N-1) array
!&gt;    On exit, V(1:K,1:K) V contains the K eigenvectors of
!&gt;    the Rayleigh quotient. The Ritz vectors
!&gt;    (returned in Z) are the product of Q from the initial QR
!&gt;    factorization (see the description of F) X (see the
!&gt;    description of X) and V.
!&gt;    </pre>
<p><i>LDV</i></p>

<pre>!&gt;    LDV (input) INTEGER, LDV &gt;= N-1
!&gt;    The leading dimension of the array V.
!&gt;    </pre>
<p><i>S</i></p>

<pre>!&gt;    S (output) COMPLEX(KIND=WP) (N-1)-by-(N-1) array
!&gt;    The array S(1:K,1:K) is used for the matrix Rayleigh
!&gt;    quotient. This content is overwritten during
!&gt;    the eigenvalue decomposition by ZGEEV.
!&gt;    See the description of K.
!&gt;    </pre>
<p><i>LDS</i></p>

<pre>!&gt;    LDS (input) INTEGER, LDS &gt;= N-1
!&gt;    The leading dimension of the array S.
!&gt;    </pre>
<p><i>ZWORK</i></p>

<pre>!&gt;    ZWORK (workspace/output) COMPLEX(KIND=WP) LWORK-by-1 array
!&gt;    On exit,
!&gt;    ZWORK(1:MIN(M,N)) contains the scalar factors of the
!&gt;    elementary reflectors as returned by ZGEQRF of the
!&gt;    M-by-N input matrix F.
!&gt;    If the call to ZGEDMDQ is only workspace query, then
!&gt;    ZWORK(1) contains the minimal complex workspace length and
!&gt;    ZWORK(2) is the optimal complex workspace length.
!&gt;    Hence, the length of work is at least 2.
!&gt;    See the description of LZWORK.
!&gt;    </pre>
<p><i>LZWORK</i></p>

<pre>!&gt;    LZWORK (input) INTEGER
!&gt;    The minimal length of the  workspace vector ZWORK.
!&gt;    LZWORK is calculated as follows:
!&gt;    Let MLWQR  = N (minimal workspace for ZGEQRF[M,N])
!&gt;        MLWDMD = minimal workspace for ZGEDMD (see the
!&gt;                 description of LWORK in ZGEDMD)
!&gt;        MLWMQR = N (minimal workspace for
!&gt;                   ZUNMQR['L','N',M,N,N])
!&gt;        MLWGQR = N (minimal workspace for ZUNGQR[M,N,N])
!&gt;        MINMN  = MIN(M,N)
!&gt;    Then
!&gt;    LZWORK = MAX(2, MIN(M,N)+MLWQR, MINMN+MLWDMD)
!&gt;    is further updated as follows:
!&gt;       if   JOBZ == 'V' or JOBZ == 'F' THEN
!&gt;            LZWORK = MAX(LZWORK, MINMN+MLWMQR)
!&gt;       if   JOBQ == 'Q' THEN
!&gt;            LZWORK = MAX(ZLWORK, MINMN+MLWGQR)
!&gt;    </pre>
<p><i>WORK</i></p>

<pre>!&gt;    WORK (workspace/output) REAL(KIND=WP) LWORK-by-1 array
!&gt;    On exit,
!&gt;    WORK(1:N-1) contains the singular values of
!&gt;    the input submatrix F(1:M,1:N-1).
!&gt;    If the call to ZGEDMDQ is only workspace query, then
!&gt;    WORK(1) contains the minimal workspace length and
!&gt;    WORK(2) is the optimal workspace length. hence, the
!&gt;    length of work is at least 2.
!&gt;    See the description of LWORK.
!&gt;    </pre>
<p><i>LWORK</i></p>

<pre>!&gt;    LWORK (input) INTEGER
!&gt;    The minimal length of the  workspace vector WORK.
!&gt;    LWORK is the same as in ZGEDMD, because in ZGEDMDQ
!&gt;    only ZGEDMD requires real workspace for snapshots
!&gt;    of dimensions MIN(M,N)-by-(N-1).
!&gt;    If on entry LWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace length for WORK.
!&gt;    </pre>
<p><i>IWORK</i></p>

<pre>!&gt;    IWORK (workspace/output) INTEGER LIWORK-by-1 array
!&gt;    Workspace that is required only if WHTSVD equals
!&gt;    2 , 3 or 4. (See the description of WHTSVD).
!&gt;    If on entry LWORK =-1 or LIWORK=-1, then the
!&gt;    minimal length of IWORK is computed and returned in
!&gt;    IWORK(1). See the description of LIWORK.
!&gt;    </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;    LIWORK (input) INTEGER
!&gt;    The minimal length of the workspace vector IWORK.
!&gt;    If WHTSVD == 1, then only IWORK(1) is used; LIWORK &gt;=1
!&gt;    Let M1=MIN(M,N), N1=N-1. Then
!&gt;    If WHTSVD == 2, then LIWORK &gt;= MAX(1,8*MIN(M1,N1))
!&gt;    If WHTSVD == 3, then LIWORK &gt;= MAX(1,M1+N1-1)
!&gt;    If WHTSVD == 4, then LIWORK &gt;= MAX(3,M1+3*N1)
!&gt;    If on entry LIWORK = -1, then a workspace query is
!&gt;    assumed and the procedure only computes the minimal
!&gt;    and the optimal workspace lengths for both WORK and
!&gt;    IWORK. See the descriptions of WORK and IWORK.
!&gt;    </pre>
<p><i>INFO</i></p>

<pre>!&gt;    INFO (output) INTEGER
!&gt;    -i &lt; 0 :: On entry, the i-th argument had an
!&gt;              illegal value
!&gt;       = 0 :: Successful return.
!&gt;       = 1 :: Void input. Quick exit (M=0 or N=0).
!&gt;       = 2 :: The SVD computation of X did not converge.
!&gt;              Suggestion: Check the input data and/or
!&gt;              repeat with different WHTSVD.
!&gt;       = 3 :: The computation of the eigenvalues did not
!&gt;              converge.
!&gt;       = 4 :: If data scaling was requested on input and
!&gt;              the procedure found inconsistency in the data
!&gt;              such that for some column index i,
!&gt;              X(:,i) = 0 but Y(:,i) /= 0, then Y(:,i) is set
!&gt;              to zero if JOBS=='C'. The computation proceeds
!&gt;              with original or modified data and warning
!&gt;              flag is set with INFO=4.
!&gt;    </pre> <p><b>Author</b></p>
<p>Zlatko Drmac</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
