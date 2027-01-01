---
title: "gesvj(3)"
name: "gesvj"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesvj/"
description: "gesvj – gesvj: SVD, Jacobi, low-level"
---

<p>gesvj – gesvj: SVD, Jacobi, low-level</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesvj (joba, jobu, jobv, m, n, a, lda, sva, mv, v, ldv, cwork, lwork, rwork, lrwork, info) CGESVJ subroutine dgesvj (joba, jobu, jobv, m, n, a, lda, sva, mv, v, ldv, work, lwork, info) DGESVJ subroutine sgesvj (joba, jobu, jobv, m, n, a, lda, sva, mv, v, ldv, work, lwork, info) SGESVJ subroutine zgesvj (joba, jobu, jobv, m, n, a, lda, sva, mv, v, ldv, cwork, lwork, rwork, lrwork, info) ZGESVJ</p> <h2>Function Documentation</h2> <h3>subroutine cgesvj (character*1 joba, character*1 jobu, character*1 jobv, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( n ) sva, integer mv, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( lwork ) cwork, integer lwork, real, dimension( lrwork ) rwork, integer lrwork, integer info)</h3>
<p><b> CGESVJ </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESVJ computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^*,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N unitary matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;          Specifies the structure of A.
!&gt;          = 'L': The input matrix A is lower triangular;
!&gt;          = 'U': The input matrix A is upper triangular;
!&gt;          = 'G': The input matrix A is general M-by-N matrix, M &gt;= N.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies whether to compute the left singular vectors
!&gt;          (columns of U):
!&gt;          = 'U' or 'F': The left singular vectors corresponding to the nonzero
!&gt;                 singular values are computed and returned in the leading
!&gt;                 columns of A. See more details in the description of A.
!&gt;                 The default numerical orthogonality threshold is set to
!&gt;                 approximately TOL=CTOL*EPS, CTOL=SQRT(M), EPS=SLAMCH('E').
!&gt;          = 'C': Analogous to JOBU='U', except that user can control the
!&gt;                 level of numerical orthogonality of the computed left
!&gt;                 singular vectors. TOL can be set to TOL = CTOL*EPS, where
!&gt;                 CTOL is given on input in the array WORK.
!&gt;                 No CTOL smaller than ONE is allowed. CTOL greater
!&gt;                 than 1 / EPS is meaningless. The option 'C'
!&gt;                 can be used if M*EPS is satisfactory orthogonality
!&gt;                 of the computed left singular vectors, so CTOL=M could
!&gt;                 save few sweeps of Jacobi rotations.
!&gt;                 See the descriptions of A and WORK(1).
!&gt;          = 'N': The matrix U is not computed. However, see the
!&gt;                 description of A.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether to compute the right singular vectors, that
!&gt;          is, the matrix V:
!&gt;          = 'V' or 'J': the matrix V is computed and returned in the array V
!&gt;          = 'A':  the Jacobi rotations are applied to the MV-by-N
!&gt;                  array V. In other words, the right singular vector
!&gt;                  matrix V is not computed explicitly; instead it is
!&gt;                  applied to an MV-by-N matrix initially stored in the
!&gt;                  first MV rows of V.
!&gt;          = 'N':  the matrix V is not computed and the array V is not
!&gt;                  referenced
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A. 1/SLAMCH('E') &gt; M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          If JOBU = 'U' .OR. JOBU = 'C':
!&gt;                 If INFO = 0 :
!&gt;                 RANKA orthonormal columns of U are returned in the
!&gt;                 leading RANKA columns of the array A. Here RANKA &lt;= N
!&gt;                 is the number of computed singular values of A that are
!&gt;                 above the underflow threshold SLAMCH('S'). The singular
!&gt;                 vectors corresponding to underflowed or zero singular
!&gt;                 values are not computed. The value of RANKA is returned
!&gt;                 in the array RWORK as RANKA=NINT(RWORK(2)). Also see the
!&gt;                 descriptions of SVA and RWORK. The computed columns of U
!&gt;                 are mutually numerically orthogonal up to approximately
!&gt;                 TOL=SQRT(M)*EPS (default); or TOL=CTOL*EPS (JOBU = 'C'),
!&gt;                 see the description of JOBU.
!&gt;                 If INFO &gt; 0,
!&gt;                 the procedure CGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps). In that case, the computed
!&gt;                 columns of U may not be orthogonal up to TOL. The output
!&gt;                 U (stored in A), SIGMA (given by the computed singular
!&gt;                 values in SVA(1:N)) and V is still a decomposition of the
!&gt;                 input matrix A in the sense that the residual
!&gt;                 || A - SCALE * U * SIGMA * V^* ||_2 / ||A||_2 is small.
!&gt;          If JOBU = 'N':
!&gt;                 If INFO = 0 :
!&gt;                 Note that the left singular vectors are 'for free' in the
!&gt;                 one-sided Jacobi SVD algorithm. However, if only the
!&gt;                 singular values are needed, the level of numerical
!&gt;                 orthogonality of U is not an issue and iterations are
!&gt;                 stopped when the columns of the iterated matrix are
!&gt;                 numerically orthogonal up to approximately M*EPS. Thus,
!&gt;                 on exit, A contains the columns of U scaled with the
!&gt;                 corresponding singular values.
!&gt;                 If INFO &gt; 0 :
!&gt;                 the procedure CGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is REAL array, dimension (N)
!&gt;          On exit,
!&gt;          If INFO = 0 :
!&gt;          depending on the value SCALE = RWORK(1), we have:
!&gt;                 If SCALE = ONE:
!&gt;                 SVA(1:N) contains the computed singular values of A.
!&gt;                 During the computation SVA contains the Euclidean column
!&gt;                 norms of the iterated matrices in the array A.
!&gt;                 If SCALE .NE. ONE:
!&gt;                 The singular values of A are SCALE*SVA(1:N), and this
!&gt;                 factored representation is due to the fact that some of the
!&gt;                 singular values of A might underflow or overflow.
!&gt;
!&gt;          If INFO &gt; 0 :
!&gt;          the procedure CGESVJ did not converge in the given number of
!&gt;          iterations (sweeps) and SCALE*SVA(1:N) may not be accurate.
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then the product of Jacobi rotations in CGESVJ
!&gt;          is applied to the first MV rows of V. See the description of JOBV.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,N)
!&gt;          If JOBV = 'V', then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'A', then V contains the product of the computed right
!&gt;                         singular vector matrix and the initial matrix in
!&gt;                         the array V.
!&gt;          If JOBV = 'N', then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V, LDV &gt;= 1.
!&gt;          If JOBV = 'V', then LDV &gt;= max(1,N).
!&gt;          If JOBV = 'A', then LDV &gt;= max(1,MV) .
!&gt; </pre>
<p><i>CWORK</i></p>

<pre>!&gt;          CWORK is COMPLEX array, dimension (max(1,LWORK))
!&gt;          Used as workspace.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER.
!&gt;          Length of CWORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= M+N, otherwise.
!&gt;
!&gt;          If on entry LWORK = -1, then a workspace query is assumed and
!&gt;          no computation is done; CWORK(1) is set to the minial (and optimal)
!&gt;          length of CWORK.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (max(6,LRWORK))
!&gt;          On entry,
!&gt;          If JOBU = 'C' :
!&gt;          RWORK(1) = CTOL, where CTOL defines the threshold for convergence.
!&gt;                    The process stops if all columns of A are mutually
!&gt;                    orthogonal up to CTOL*EPS, EPS=SLAMCH('E').
!&gt;                    It is required that CTOL &gt;= ONE, i.e. it is not
!&gt;                    allowed to force the routine to obtain orthogonality
!&gt;                    below EPSILON.
!&gt;          On exit,
!&gt;          RWORK(1) = SCALE is the scaling factor such that SCALE*SVA(1:N)
!&gt;                    are the computed singular values of A.
!&gt;                    (See description of SVA().)
!&gt;          RWORK(2) = NINT(RWORK(2)) is the number of the computed nonzero
!&gt;                    singular values.
!&gt;          RWORK(3) = NINT(RWORK(3)) is the number of the computed singular
!&gt;                    values that are larger than the underflow threshold.
!&gt;          RWORK(4) = NINT(RWORK(4)) is the number of sweeps of Jacobi
!&gt;                    rotations needed for numerical convergence.
!&gt;          RWORK(5) = max_{i.NE.j} |COS(A(:,i),A(:,j))| in the last sweep.
!&gt;                    This is useful information in cases when CGESVJ did
!&gt;                    not converge, as it can be used to estimate whether
!&gt;                    the output is still useful and for post festum analysis.
!&gt;          RWORK(6) = the largest absolute value over all sines of the
!&gt;                    Jacobi rotation angles in the last sweep. It can be
!&gt;                    useful for a post festum analysis.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;         LRWORK is INTEGER
!&gt;         Length of RWORK.
!&gt;         LRWORK &gt;= 1, if MIN(M,N) = 0, and LRWORK &gt;= MAX(6,N), otherwise
!&gt;
!&gt;         If on entry LRWORK = -1, then a workspace query is assumed and
!&gt;         no computation is done; RWORK(1) is set to the minial (and optimal)
!&gt;         length of RWORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt;          &gt; 0:  CGESVJ did not converge in the maximal allowed number
!&gt;                (NSWEEP=30) of sweeps. The output may still be useful.
!&gt;                See the description of RWORK.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; The orthogonal N-by-N matrix V is obtained as a product of Jacobi plane
!&gt; rotations. In the case of underflow of the tangent of the Jacobi angle, a
!&gt; modified Jacobi transformation of Drmac [3] is used. Pivot strategy uses
!&gt; column interchanges of de Rijk [1]. The relative accuracy of the computed
!&gt; singular values and the accuracy of the computed singular vectors (in
!&gt; angle metric) is as guaranteed by the theory of Demmel and Veselic [2].
!&gt; The condition number that determines the accuracy in the full rank case
!&gt; is essentially min_{D=diag} kappa(A*D), where kappa(.) is the
!&gt; spectral condition number. The best performance of this Jacobi SVD
!&gt; procedure is achieved if used in an  accelerated version of Drmac and
!&gt; Veselic [4,5], and it is the kernel routine in the SIGMA library [6].
!&gt; Some tuning parameters (marked with [TP]) are available for the
!&gt; implementer.
!&gt; The computational range for the nonzero singular values is the  machine
!&gt; number interval ( UNDERFLOW , OVERFLOW ). In extreme cases, even
!&gt; denormalized singular values can be computed with the corresponding
!&gt; gradual loss of accurate digits.
!&gt; </pre> <p><b>Contributor:</b></p> 

<pre>!&gt;
!&gt;  ============
!&gt;
!&gt;  Zlatko Drmac (Zagreb, Croatia)
!&gt;
!&gt; </pre> <p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] P. P. M. De Rijk: A one-sided Jacobi algorithm for computing the
!&gt;    singular value decomposition on a vector computer.
!&gt;    SIAM J. Sci. Stat. Comp., Vol. 10 (1998), pp. 359-371.
!&gt; [2] J. Demmel and K. Veselic: Jacobi method is more accurate than QR.
!&gt; [3] Z. Drmac: Implementation of Jacobi rotations for accurate singular
!&gt;    value computation in floating point arithmetic.
!&gt;    SIAM J. Sci. Comp., Vol. 18 (1997), pp. 1200-1222.
!&gt; [4] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;    SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;    LAPACK Working note 169.
!&gt; [5] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;    SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;    LAPACK Working note 170.
!&gt; [6] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;    QSVD, (H,K)-SVD computations.
!&gt;    Department of Mathematics, University of Zagreb, 2008, 2015.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p> 

<pre>!&gt;  ===========================
!&gt;  Please report all bugs and send interesting test examples and comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <h3>subroutine dgesvj (character*1 joba, character*1 jobu, character*1 jobv, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( n ) sva, integer mv, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( lwork ) work, integer lwork, integer info)</h3>
<p><b>DGESVJ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESVJ computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^t,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N orthogonal matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; DGESVJ can sometimes compute tiny singular values and their singular vectors much
!&gt; more accurately than other SVD routines, see below under Further Details.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;          Specifies the structure of A.
!&gt;          = 'L': The input matrix A is lower triangular;
!&gt;          = 'U': The input matrix A is upper triangular;
!&gt;          = 'G': The input matrix A is general M-by-N matrix, M &gt;= N.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies whether to compute the left singular vectors
!&gt;          (columns of U):
!&gt;          = 'U': The left singular vectors corresponding to the nonzero
!&gt;                 singular values are computed and returned in the leading
!&gt;                 columns of A. See more details in the description of A.
!&gt;                 The default numerical orthogonality threshold is set to
!&gt;                 approximately TOL=CTOL*EPS, CTOL=DSQRT(M), EPS=DLAMCH('E').
!&gt;          = 'C': Analogous to JOBU='U', except that user can control the
!&gt;                 level of numerical orthogonality of the computed left
!&gt;                 singular vectors. TOL can be set to TOL = CTOL*EPS, where
!&gt;                 CTOL is given on input in the array WORK.
!&gt;                 No CTOL smaller than ONE is allowed. CTOL greater
!&gt;                 than 1 / EPS is meaningless. The option 'C'
!&gt;                 can be used if M*EPS is satisfactory orthogonality
!&gt;                 of the computed left singular vectors, so CTOL=M could
!&gt;                 save few sweeps of Jacobi rotations.
!&gt;                 See the descriptions of A and WORK(1).
!&gt;          = 'N': The matrix U is not computed. However, see the
!&gt;                 description of A.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether to compute the right singular vectors, that
!&gt;          is, the matrix V:
!&gt;          = 'V':  the matrix V is computed and returned in the array V
!&gt;          = 'A':  the Jacobi rotations are applied to the MV-by-N
!&gt;                  array V. In other words, the right singular vector
!&gt;                  matrix V is not computed explicitly, instead it is
!&gt;                  applied to an MV-by-N matrix initially stored in the
!&gt;                  first MV rows of V.
!&gt;          = 'N':  the matrix V is not computed and the array V is not
!&gt;                  referenced
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A. 1/DLAMCH('E') &gt; M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit :
!&gt;          If JOBU = 'U' .OR. JOBU = 'C' :
!&gt;                 If INFO = 0 :
!&gt;                 RANKA orthonormal columns of U are returned in the
!&gt;                 leading RANKA columns of the array A. Here RANKA &lt;= N
!&gt;                 is the number of computed singular values of A that are
!&gt;                 above the underflow threshold DLAMCH('S'). The singular
!&gt;                 vectors corresponding to underflowed or zero singular
!&gt;                 values are not computed. The value of RANKA is returned
!&gt;                 in the array WORK as RANKA=NINT(WORK(2)). Also see the
!&gt;                 descriptions of SVA and WORK. The computed columns of U
!&gt;                 are mutually numerically orthogonal up to approximately
!&gt;                 TOL=DSQRT(M)*EPS (default); or TOL=CTOL*EPS (JOBU = 'C'),
!&gt;                 see the description of JOBU.
!&gt;                 If INFO &gt; 0 :
!&gt;                 the procedure DGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps). In that case, the computed
!&gt;                 columns of U may not be orthogonal up to TOL. The output
!&gt;                 U (stored in A), SIGMA (given by the computed singular
!&gt;                 values in SVA(1:N)) and V is still a decomposition of the
!&gt;                 input matrix A in the sense that the residual
!&gt;                 ||A-SCALE*U*SIGMA*V^T||_2 / ||A||_2 is small.
!&gt;
!&gt;          If JOBU = 'N' :
!&gt;                 If INFO = 0 :
!&gt;                 Note that the left singular vectors are 'for free' in the
!&gt;                 one-sided Jacobi SVD algorithm. However, if only the
!&gt;                 singular values are needed, the level of numerical
!&gt;                 orthogonality of U is not an issue and iterations are
!&gt;                 stopped when the columns of the iterated matrix are
!&gt;                 numerically orthogonal up to approximately M*EPS. Thus,
!&gt;                 on exit, A contains the columns of U scaled with the
!&gt;                 corresponding singular values.
!&gt;                 If INFO &gt; 0 :
!&gt;                 the procedure DGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit :
!&gt;          If INFO = 0 :
!&gt;          depending on the value SCALE = WORK(1), we have:
!&gt;                 If SCALE = ONE :
!&gt;                 SVA(1:N) contains the computed singular values of A.
!&gt;                 During the computation SVA contains the Euclidean column
!&gt;                 norms of the iterated matrices in the array A.
!&gt;                 If SCALE .NE. ONE :
!&gt;                 The singular values of A are SCALE*SVA(1:N), and this
!&gt;                 factored representation is due to the fact that some of the
!&gt;                 singular values of A might underflow or overflow.
!&gt;          If INFO &gt; 0 :
!&gt;          the procedure DGESVJ did not converge in the given number of
!&gt;          iterations (sweeps) and SCALE*SVA(1:N) may not be accurate.
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then the product of Jacobi rotations in DGESVJ
!&gt;          is applied to the first MV rows of V. See the description of JOBV.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,N)
!&gt;          If JOBV = 'V', then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'A', then V contains the product of the computed right
!&gt;                         singular vector matrix and the initial matrix in
!&gt;                         the array V.
!&gt;          If JOBV = 'N', then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V, LDV &gt;= 1.
!&gt;          If JOBV = 'V', then LDV &gt;= max(1,N).
!&gt;          If JOBV = 'A', then LDV &gt;= max(1,MV) .
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On entry :
!&gt;          If JOBU = 'C' :
!&gt;          WORK(1) = CTOL, where CTOL defines the threshold for convergence.
!&gt;                    The process stops if all columns of A are mutually
!&gt;                    orthogonal up to CTOL*EPS, EPS=DLAMCH('E').
!&gt;                    It is required that CTOL &gt;= ONE, i.e. it is not
!&gt;                    allowed to force the routine to obtain orthogonality
!&gt;                    below EPS.
!&gt;          On exit :
!&gt;          WORK(1) = SCALE is the scaling factor such that SCALE*SVA(1:N)
!&gt;                    are the computed singular values of A.
!&gt;                    (See description of SVA().)
!&gt;          WORK(2) = NINT(WORK(2)) is the number of the computed nonzero
!&gt;                    singular values.
!&gt;          WORK(3) = NINT(WORK(3)) is the number of the computed singular
!&gt;                    values that are larger than the underflow threshold.
!&gt;          WORK(4) = NINT(WORK(4)) is the number of sweeps of Jacobi
!&gt;                    rotations needed for numerical convergence.
!&gt;          WORK(5) = max_{i.NE.j} |COS(A(:,i),A(:,j))| in the last sweep.
!&gt;                    This is useful information in cases when DGESVJ did
!&gt;                    not converge, as it can be used to estimate whether
!&gt;                    the output is still useful and for post festum analysis.
!&gt;          WORK(6) = the largest absolute value over all sines of the
!&gt;                    Jacobi rotation angles in the last sweep. It can be
!&gt;                    useful for a post festum analysis.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MAX(6,M+N), otherwise.
!&gt;
!&gt;          If on entry LWORK = -1, then a workspace query is assumed and
!&gt;          no computation is done; WORK(1) is set to the minial (and optimal)
!&gt;          length of WORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt;          &gt; 0:  DGESVJ did not converge in the maximal allowed number (30)
!&gt;                of sweeps. The output may still be useful. See the
!&gt;                description of WORK.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The orthogonal N-by-N matrix V is obtained as a product of Jacobi plane
!&gt;  rotations. The rotations are implemented as fast scaled rotations of
!&gt;  Anda and Park [1]. In the case of underflow of the Jacobi angle, a
!&gt;  modified Jacobi transformation of Drmac [4] is used. Pivot strategy uses
!&gt;  column interchanges of de Rijk [2]. The relative accuracy of the computed
!&gt;  singular values and the accuracy of the computed singular vectors (in
!&gt;  angle metric) is as guaranteed by the theory of Demmel and Veselic [3].
!&gt;  The condition number that determines the accuracy in the full rank case
!&gt;  is essentially min_{D=diag} kappa(A*D), where kappa(.) is the
!&gt;  spectral condition number. The best performance of this Jacobi SVD
!&gt;  procedure is achieved if used in an  accelerated version of Drmac and
!&gt;  Veselic [5,6], and it is the kernel routine in the SIGMA library [7].
!&gt;  Some tuning parameters (marked with [TP]) are available for the
!&gt;  implementer.
!&gt;  The computational range for the nonzero singular values is the  machine
!&gt;  number interval ( UNDERFLOW , OVERFLOW ). In extreme cases, even
!&gt;  denormalized singular values can be computed with the corresponding
!&gt;  gradual loss of accurate digits.
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  ============
!&gt;
!&gt;  Zlatko Drmac (Zagreb, Croatia) and Kresimir Veselic (Hagen, Germany)
!&gt; </pre> <p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] A. A. Anda and H. Park: Fast plane rotations with dynamic scaling.
!&gt;     SIAM J. matrix Anal. Appl., Vol. 15 (1994), pp. 162-174.
!&gt; [2] P. P. M. De Rijk: A one-sided Jacobi algorithm for computing the
!&gt;     singular value decomposition on a vector computer.
!&gt;     SIAM J. Sci. Stat. Comp., Vol. 10 (1998), pp. 359-371.
!&gt; [3] J. Demmel and K. Veselic: Jacobi method is more accurate than QR.
!&gt; [4] Z. Drmac: Implementation of Jacobi rotations for accurate singular
!&gt;     value computation in floating point arithmetic.
!&gt;     SIAM J. Sci. Comp., Vol. 18 (1997), pp. 1200-1222.
!&gt; [5] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;     LAPACK Working note 169.
!&gt; [6] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;     SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;     LAPACK Working note 170.
!&gt; [7] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;     QSVD, (H,K)-SVD computations.
!&gt;     Department of Mathematics, University of Zagreb, 2008.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p> 

<pre>!&gt;  ===========================
!&gt;  Please report all bugs and send interesting test examples and comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <h3>subroutine sgesvj (character*1 joba, character*1 jobu, character*1 jobv, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( n ) sva, integer mv, real, dimension( ldv, * ) v, integer ldv, real, dimension( lwork ) work, integer lwork, integer info)</h3>
<p><b>SGESVJ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESVJ computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^t,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N orthogonal matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; SGESVJ can sometimes compute tiny singular values and their singular vectors much
!&gt; more accurately than other SVD routines, see below under Further Details.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;          Specifies the structure of A.
!&gt;          = 'L': The input matrix A is lower triangular;
!&gt;          = 'U': The input matrix A is upper triangular;
!&gt;          = 'G': The input matrix A is general M-by-N matrix, M &gt;= N.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies whether to compute the left singular vectors
!&gt;          (columns of U):
!&gt;          = 'U': The left singular vectors corresponding to the nonzero
!&gt;                 singular values are computed and returned in the leading
!&gt;                 columns of A. See more details in the description of A.
!&gt;                 The default numerical orthogonality threshold is set to
!&gt;                 approximately TOL=CTOL*EPS, CTOL=SQRT(M), EPS=SLAMCH('E').
!&gt;          = 'C': Analogous to JOBU='U', except that user can control the
!&gt;                 level of numerical orthogonality of the computed left
!&gt;                 singular vectors. TOL can be set to TOL = CTOL*EPS, where
!&gt;                 CTOL is given on input in the array WORK.
!&gt;                 No CTOL smaller than ONE is allowed. CTOL greater
!&gt;                 than 1 / EPS is meaningless. The option 'C'
!&gt;                 can be used if M*EPS is satisfactory orthogonality
!&gt;                 of the computed left singular vectors, so CTOL=M could
!&gt;                 save few sweeps of Jacobi rotations.
!&gt;                 See the descriptions of A and WORK(1).
!&gt;          = 'N': The matrix U is not computed. However, see the
!&gt;                 description of A.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether to compute the right singular vectors, that
!&gt;          is, the matrix V:
!&gt;          = 'V':  the matrix V is computed and returned in the array V
!&gt;          = 'A':  the Jacobi rotations are applied to the MV-by-N
!&gt;                  array V. In other words, the right singular vector
!&gt;                  matrix V is not computed explicitly; instead it is
!&gt;                  applied to an MV-by-N matrix initially stored in the
!&gt;                  first MV rows of V.
!&gt;          = 'N':  the matrix V is not computed and the array V is not
!&gt;                  referenced
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A. 1/SLAMCH('E') &gt; M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          If JOBU = 'U' .OR. JOBU = 'C':
!&gt;                 If INFO = 0:
!&gt;                 RANKA orthonormal columns of U are returned in the
!&gt;                 leading RANKA columns of the array A. Here RANKA &lt;= N
!&gt;                 is the number of computed singular values of A that are
!&gt;                 above the underflow threshold SLAMCH('S'). The singular
!&gt;                 vectors corresponding to underflowed or zero singular
!&gt;                 values are not computed. The value of RANKA is returned
!&gt;                 in the array WORK as RANKA=NINT(WORK(2)). Also see the
!&gt;                 descriptions of SVA and WORK. The computed columns of U
!&gt;                 are mutually numerically orthogonal up to approximately
!&gt;                 TOL=SQRT(M)*EPS (default); or TOL=CTOL*EPS (JOBU = 'C'),
!&gt;                 see the description of JOBU.
!&gt;                 If INFO &gt; 0,
!&gt;                 the procedure SGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps). In that case, the computed
!&gt;                 columns of U may not be orthogonal up to TOL. The output
!&gt;                 U (stored in A), SIGMA (given by the computed singular
!&gt;                 values in SVA(1:N)) and V is still a decomposition of the
!&gt;                 input matrix A in the sense that the residual
!&gt;                 ||A-SCALE*U*SIGMA*V^T||_2 / ||A||_2 is small.
!&gt;          If JOBU = 'N':
!&gt;                 If INFO = 0:
!&gt;                 Note that the left singular vectors are 'for free' in the
!&gt;                 one-sided Jacobi SVD algorithm. However, if only the
!&gt;                 singular values are needed, the level of numerical
!&gt;                 orthogonality of U is not an issue and iterations are
!&gt;                 stopped when the columns of the iterated matrix are
!&gt;                 numerically orthogonal up to approximately M*EPS. Thus,
!&gt;                 on exit, A contains the columns of U scaled with the
!&gt;                 corresponding singular values.
!&gt;                 If INFO &gt; 0:
!&gt;                 the procedure SGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is REAL array, dimension (N)
!&gt;          On exit,
!&gt;          If INFO = 0 :
!&gt;          depending on the value SCALE = WORK(1), we have:
!&gt;                 If SCALE = ONE:
!&gt;                 SVA(1:N) contains the computed singular values of A.
!&gt;                 During the computation SVA contains the Euclidean column
!&gt;                 norms of the iterated matrices in the array A.
!&gt;                 If SCALE .NE. ONE:
!&gt;                 The singular values of A are SCALE*SVA(1:N), and this
!&gt;                 factored representation is due to the fact that some of the
!&gt;                 singular values of A might underflow or overflow.
!&gt;
!&gt;          If INFO &gt; 0 :
!&gt;          the procedure SGESVJ did not converge in the given number of
!&gt;          iterations (sweeps) and SCALE*SVA(1:N) may not be accurate.
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then the product of Jacobi rotations in SGESVJ
!&gt;          is applied to the first MV rows of V. See the description of JOBV.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,N)
!&gt;          If JOBV = 'V', then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'A', then V contains the product of the computed right
!&gt;                         singular vector matrix and the initial matrix in
!&gt;                         the array V.
!&gt;          If JOBV = 'N', then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V, LDV &gt;= 1.
!&gt;          If JOBV = 'V', then LDV &gt;= max(1,N).
!&gt;          If JOBV = 'A', then LDV &gt;= max(1,MV) .
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On entry,
!&gt;          If JOBU = 'C' :
!&gt;          WORK(1) = CTOL, where CTOL defines the threshold for convergence.
!&gt;                    The process stops if all columns of A are mutually
!&gt;                    orthogonal up to CTOL*EPS, EPS=SLAMCH('E').
!&gt;                    It is required that CTOL &gt;= ONE, i.e. it is not
!&gt;                    allowed to force the routine to obtain orthogonality
!&gt;                    below EPSILON.
!&gt;          On exit,
!&gt;          WORK(1) = SCALE is the scaling factor such that SCALE*SVA(1:N)
!&gt;                    are the computed singular vcalues of A.
!&gt;                    (See description of SVA().)
!&gt;          WORK(2) = NINT(WORK(2)) is the number of the computed nonzero
!&gt;                    singular values.
!&gt;          WORK(3) = NINT(WORK(3)) is the number of the computed singular
!&gt;                    values that are larger than the underflow threshold.
!&gt;          WORK(4) = NINT(WORK(4)) is the number of sweeps of Jacobi
!&gt;                    rotations needed for numerical convergence.
!&gt;          WORK(5) = max_{i.NE.j} |COS(A(:,i),A(:,j))| in the last sweep.
!&gt;                    This is useful information in cases when SGESVJ did
!&gt;                    not converge, as it can be used to estimate whether
!&gt;                    the output is still useful and for post festum analysis.
!&gt;          WORK(6) = the largest absolute value over all sines of the
!&gt;                    Jacobi rotation angles in the last sweep. It can be
!&gt;                    useful for a post festum analysis.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          Length of WORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= MAX(6,M+N), otherwise.
!&gt;
!&gt;          If on entry LWORK = -1, then a workspace query is assumed and
!&gt;          no computation is done; WORK(1) is set to the minial (and optimal)
!&gt;          length of WORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt;          &gt; 0:  SGESVJ did not converge in the maximal allowed number (30)
!&gt;                of sweeps. The output may still be useful. See the
!&gt;                description of WORK.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>The orthogonal N-by-N matrix V is obtained as a product of Jacobi plane rotations. The rotations are implemented as fast scaled rotations of Anda and Park [1]. In the case of underflow of the Jacobi angle, a modified Jacobi transformation of Drmac [4] is used. Pivot strategy uses column interchanges of de Rijk [2]. The relative accuracy of the computed singular values and the accuracy of the computed singular vectors (in angle metric) is as guaranteed by the theory of Demmel and Veselic [3]. The condition number that determines the accuracy in the full rank case is essentially min_{D=diag} kappa(A*D), where kappa(.) is the spectral condition number. The best performance of this Jacobi SVD procedure is achieved if used in an accelerated version of Drmac and Veselic [5,6], and it is the kernel routine in the SIGMA library [7]. Some tuning parameters (marked with [TP]) are available for the implementer.
<br/>
The computational range for the nonzero singular values is the machine number interval ( UNDERFLOW , OVERFLOW ). In extreme cases, even denormalized singular values can be computed with the corresponding gradual loss of accurate digits.</p>
<p><b>Contributors:</b></p>
<p>Zlatko Drmac (Zagreb, Croatia) and Kresimir Veselic (Hagen, Germany)</p>
<p><b>References:</b></p>
<p>[1] A. A. Anda and H. Park: Fast plane rotations with dynamic scaling.
<br/> SIAM J. matrix Anal. Appl., Vol. 15 (1994), pp. 162-174.</p><p>[2] P. P. M. De Rijk: A one-sided Jacobi algorithm for computing the singular value decomposition on a vector computer. <br/> SIAM J. Sci. Stat. Comp., Vol. 10 (1998), pp. 359-371.</p>
<p>[3] J. Demmel and K. Veselic: Jacobi method is more accurate than QR. <br/> [4] Z. Drmac: Implementation of Jacobi rotations for accurate singular value computation in floating point arithmetic. <br/> SIAM J. Sci. Comp., Vol. 18 (1997), pp. 1200-1222.</p>
<p>[5] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I. <br/> SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342. <br/> LAPACK Working note 169.</p>
<p>[6] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II. <br/> SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362. <br/> LAPACK Working note 170.</p>
<p>[7] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV, QSVD, (H,K)-SVD computations. <br/> Department of Mathematics, University of Zagreb, 2008.</p> <p><b>Bugs, Examples and Comments:</b></p>
<p>Please report all bugs and send interesting test examples and comments to drmac@math.hr. Thank you.</p> <h3>subroutine zgesvj (character*1 joba, character*1 jobu, character*1 jobv, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( n ) sva, integer mv, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( lwork ) cwork, integer lwork, double precision, dimension( lrwork ) rwork, integer lrwork, integer info)</h3>
<p><b> ZGESVJ </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGESVJ computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, where M &gt;= N. The SVD of A is written as
!&gt;                                    [++]   [xx]   [x0]   [xx]
!&gt;              A = U * SIGMA * V^*,  [++] = [xx] * [ox] * [xx]
!&gt;                                    [++]   [xx]
!&gt; where SIGMA is an N-by-N diagonal matrix, U is an M-by-N orthonormal
!&gt; matrix, and V is an N-by-N unitary matrix. The diagonal elements
!&gt; of SIGMA are the singular values of A. The columns of U and V are the
!&gt; left and the right singular vectors of A, respectively.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBA</i></p>
<pre>!&gt;          JOBA is CHARACTER*1
!&gt;          Specifies the structure of A.
!&gt;          = 'L': The input matrix A is lower triangular;
!&gt;          = 'U': The input matrix A is upper triangular;
!&gt;          = 'G': The input matrix A is general M-by-N matrix, M &gt;= N.
!&gt; </pre>
<p><i>JOBU</i></p>

<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies whether to compute the left singular vectors
!&gt;          (columns of U):
!&gt;          = 'U' or 'F': The left singular vectors corresponding to the nonzero
!&gt;                 singular values are computed and returned in the leading
!&gt;                 columns of A. See more details in the description of A.
!&gt;                 The default numerical orthogonality threshold is set to
!&gt;                 approximately TOL=CTOL*EPS, CTOL=SQRT(M), EPS=DLAMCH('E').
!&gt;          = 'C': Analogous to JOBU='U', except that user can control the
!&gt;                 level of numerical orthogonality of the computed left
!&gt;                 singular vectors. TOL can be set to TOL = CTOL*EPS, where
!&gt;                 CTOL is given on input in the array WORK.
!&gt;                 No CTOL smaller than ONE is allowed. CTOL greater
!&gt;                 than 1 / EPS is meaningless. The option 'C'
!&gt;                 can be used if M*EPS is satisfactory orthogonality
!&gt;                 of the computed left singular vectors, so CTOL=M could
!&gt;                 save few sweeps of Jacobi rotations.
!&gt;                 See the descriptions of A and WORK(1).
!&gt;          = 'N': The matrix U is not computed. However, see the
!&gt;                 description of A.
!&gt; </pre>
<p><i>JOBV</i></p>

<pre>!&gt;          JOBV is CHARACTER*1
!&gt;          Specifies whether to compute the right singular vectors, that
!&gt;          is, the matrix V:
!&gt;          = 'V' or 'J': the matrix V is computed and returned in the array V
!&gt;          = 'A':  the Jacobi rotations are applied to the MV-by-N
!&gt;                  array V. In other words, the right singular vector
!&gt;                  matrix V is not computed explicitly; instead it is
!&gt;                  applied to an MV-by-N matrix initially stored in the
!&gt;                  first MV rows of V.
!&gt;          = 'N':  the matrix V is not computed and the array V is not
!&gt;                  referenced
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A. 1/DLAMCH('E') &gt; M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.
!&gt;          M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit,
!&gt;          If JOBU = 'U' .OR. JOBU = 'C':
!&gt;                 If INFO = 0 :
!&gt;                 RANKA orthonormal columns of U are returned in the
!&gt;                 leading RANKA columns of the array A. Here RANKA &lt;= N
!&gt;                 is the number of computed singular values of A that are
!&gt;                 above the underflow threshold DLAMCH('S'). The singular
!&gt;                 vectors corresponding to underflowed or zero singular
!&gt;                 values are not computed. The value of RANKA is returned
!&gt;                 in the array RWORK as RANKA=NINT(RWORK(2)). Also see the
!&gt;                 descriptions of SVA and RWORK. The computed columns of U
!&gt;                 are mutually numerically orthogonal up to approximately
!&gt;                 TOL=SQRT(M)*EPS (default); or TOL=CTOL*EPS (JOBU = 'C'),
!&gt;                 see the description of JOBU.
!&gt;                 If INFO &gt; 0,
!&gt;                 the procedure ZGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps). In that case, the computed
!&gt;                 columns of U may not be orthogonal up to TOL. The output
!&gt;                 U (stored in A), SIGMA (given by the computed singular
!&gt;                 values in SVA(1:N)) and V is still a decomposition of the
!&gt;                 input matrix A in the sense that the residual
!&gt;                 || A - SCALE * U * SIGMA * V^* ||_2 / ||A||_2 is small.
!&gt;          If JOBU = 'N':
!&gt;                 If INFO = 0 :
!&gt;                 Note that the left singular vectors are 'for free' in the
!&gt;                 one-sided Jacobi SVD algorithm. However, if only the
!&gt;                 singular values are needed, the level of numerical
!&gt;                 orthogonality of U is not an issue and iterations are
!&gt;                 stopped when the columns of the iterated matrix are
!&gt;                 numerically orthogonal up to approximately M*EPS. Thus,
!&gt;                 on exit, A contains the columns of U scaled with the
!&gt;                 corresponding singular values.
!&gt;                 If INFO &gt; 0:
!&gt;                 the procedure ZGESVJ did not converge in the given number
!&gt;                 of iterations (sweeps).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>SVA</i></p>

<pre>!&gt;          SVA is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit,
!&gt;          If INFO = 0 :
!&gt;          depending on the value SCALE = RWORK(1), we have:
!&gt;                 If SCALE = ONE:
!&gt;                 SVA(1:N) contains the computed singular values of A.
!&gt;                 During the computation SVA contains the Euclidean column
!&gt;                 norms of the iterated matrices in the array A.
!&gt;                 If SCALE .NE. ONE:
!&gt;                 The singular values of A are SCALE*SVA(1:N), and this
!&gt;                 factored representation is due to the fact that some of the
!&gt;                 singular values of A might underflow or overflow.
!&gt;
!&gt;          If INFO &gt; 0:
!&gt;          the procedure ZGESVJ did not converge in the given number of
!&gt;          iterations (sweeps) and SCALE*SVA(1:N) may not be accurate.
!&gt; </pre>
<p><i>MV</i></p>

<pre>!&gt;          MV is INTEGER
!&gt;          If JOBV = 'A', then the product of Jacobi rotations in ZGESVJ
!&gt;          is applied to the first MV rows of V. See the description of JOBV.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,N)
!&gt;          If JOBV = 'V', then V contains on exit the N-by-N matrix of
!&gt;                         the right singular vectors;
!&gt;          If JOBV = 'A', then V contains the product of the computed right
!&gt;                         singular vector matrix and the initial matrix in
!&gt;                         the array V.
!&gt;          If JOBV = 'N', then V is not referenced.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V, LDV &gt;= 1.
!&gt;          If JOBV = 'V', then LDV &gt;= MAX(1,N).
!&gt;          If JOBV = 'A', then LDV &gt;= MAX(1,MV) .
!&gt; </pre>
<p><i>CWORK</i></p>

<pre>!&gt;          CWORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          Used as workspace.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER.
!&gt;          Length of CWORK.
!&gt;          LWORK &gt;= 1, if MIN(M,N) = 0, and LWORK &gt;= M+N, otherwise.
!&gt;
!&gt;          If on entry LWORK = -1, then a workspace query is assumed and
!&gt;          no computation is done; CWORK(1) is set to the minial (and optimal)
!&gt;          length of CWORK.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (max(6,LRWORK))
!&gt;          On entry,
!&gt;          If JOBU = 'C' :
!&gt;          RWORK(1) = CTOL, where CTOL defines the threshold for convergence.
!&gt;                    The process stops if all columns of A are mutually
!&gt;                    orthogonal up to CTOL*EPS, EPS=DLAMCH('E').
!&gt;                    It is required that CTOL &gt;= ONE, i.e. it is not
!&gt;                    allowed to force the routine to obtain orthogonality
!&gt;                    below EPSILON.
!&gt;          On exit,
!&gt;          RWORK(1) = SCALE is the scaling factor such that SCALE*SVA(1:N)
!&gt;                    are the computed singular values of A.
!&gt;                    (See description of SVA().)
!&gt;          RWORK(2) = NINT(RWORK(2)) is the number of the computed nonzero
!&gt;                    singular values.
!&gt;          RWORK(3) = NINT(RWORK(3)) is the number of the computed singular
!&gt;                    values that are larger than the underflow threshold.
!&gt;          RWORK(4) = NINT(RWORK(4)) is the number of sweeps of Jacobi
!&gt;                    rotations needed for numerical convergence.
!&gt;          RWORK(5) = max_{i.NE.j} |COS(A(:,i),A(:,j))| in the last sweep.
!&gt;                    This is useful information in cases when ZGESVJ did
!&gt;                    not converge, as it can be used to estimate whether
!&gt;                    the output is still useful and for post festum analysis.
!&gt;          RWORK(6) = the largest absolute value over all sines of the
!&gt;                    Jacobi rotation angles in the last sweep. It can be
!&gt;                    useful for a post festum analysis.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;         LRWORK is INTEGER
!&gt;         Length of RWORK.
!&gt;         LRWORK &gt;= 1, if MIN(M,N) = 0, and LRWORK &gt;= MAX(6,N), otherwise.
!&gt;
!&gt;         If on entry LRWORK = -1, then a workspace query is assumed and
!&gt;         no computation is done; RWORK(1) is set to the minial (and optimal)
!&gt;         length of RWORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, then the i-th argument had an illegal value
!&gt;          &gt; 0:  ZGESVJ did not converge in the maximal allowed number
!&gt;                (NSWEEP=30) of sweeps. The output may still be useful.
!&gt;                See the description of RWORK.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; The orthogonal N-by-N matrix V is obtained as a product of Jacobi plane
!&gt; rotations. In the case of underflow of the tangent of the Jacobi angle, a
!&gt; modified Jacobi transformation of Drmac [3] is used. Pivot strategy uses
!&gt; column interchanges of de Rijk [1]. The relative accuracy of the computed
!&gt; singular values and the accuracy of the computed singular vectors (in
!&gt; angle metric) is as guaranteed by the theory of Demmel and Veselic [2].
!&gt; The condition number that determines the accuracy in the full rank case
!&gt; is essentially min_{D=diag} kappa(A*D), where kappa(.) is the
!&gt; spectral condition number. The best performance of this Jacobi SVD
!&gt; procedure is achieved if used in an  accelerated version of Drmac and
!&gt; Veselic [4,5], and it is the kernel routine in the SIGMA library [6].
!&gt; Some tuning parameters (marked with [TP]) are available for the
!&gt; implementer.
!&gt; The computational range for the nonzero singular values is the  machine
!&gt; number interval ( UNDERFLOW , OVERFLOW ). In extreme cases, even
!&gt; denormalized singular values can be computed with the corresponding
!&gt; gradual loss of accurate digits.
!&gt; </pre> <p><b>Contributor:</b></p> 

<pre>!&gt;
!&gt;  ============
!&gt;
!&gt;  Zlatko Drmac (Zagreb, Croatia)
!&gt;
!&gt; </pre> <p><b>References:</b></p> 

<pre>!&gt;
!&gt; [1] P. P. M. De Rijk: A one-sided Jacobi algorithm for computing the
!&gt;    singular value decomposition on a vector computer.
!&gt;    SIAM J. Sci. Stat. Comp., Vol. 10 (1998), pp. 359-371.
!&gt; [2] J. Demmel and K. Veselic: Jacobi method is more accurate than QR.
!&gt; [3] Z. Drmac: Implementation of Jacobi rotations for accurate singular
!&gt;    value computation in floating point arithmetic.
!&gt;    SIAM J. Sci. Comp., Vol. 18 (1997), pp. 1200-1222.
!&gt; [4] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm I.
!&gt;    SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1322-1342.
!&gt;    LAPACK Working note 169.
!&gt; [5] Z. Drmac and K. Veselic: New fast and accurate Jacobi SVD algorithm II.
!&gt;    SIAM J. Matrix Anal. Appl. Vol. 35, No. 2 (2008), pp. 1343-1362.
!&gt;    LAPACK Working note 170.
!&gt; [6] Z. Drmac: SIGMA - mathematical software library for accurate SVD, PSV,
!&gt;    QSVD, (H,K)-SVD computations.
!&gt;    Department of Mathematics, University of Zagreb, 2008, 2015.
!&gt; </pre> <p><b>Bugs, examples and comments:</b></p> 

<pre>!&gt;  ===========================
!&gt;  Please report all bugs and send interesting test examples and comments to
!&gt;  drmac@math.hr. Thank you.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
