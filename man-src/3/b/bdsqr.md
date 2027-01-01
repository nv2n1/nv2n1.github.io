---
title: "bdsqr(3)"
name: "bdsqr"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bdsqr/"
description: "bdsqr – bdsqr: bidiagonal SVD, QR iteration (dqds)"
---

<p>bdsqr – bdsqr: bidiagonal SVD, QR iteration (dqds)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cbdsqr (uplo, n, ncvt, nru, ncc, d, e, vt, ldvt, u, ldu, c, ldc, rwork, info) CBDSQR subroutine dbdsqr (uplo, n, ncvt, nru, ncc, d, e, vt, ldvt, u, ldu, c, ldc, work, info) DBDSQR subroutine sbdsqr (uplo, n, ncvt, nru, ncc, d, e, vt, ldvt, u, ldu, c, ldc, work, info) SBDSQR subroutine zbdsqr (uplo, n, ncvt, nru, ncc, d, e, vt, ldvt, u, ldu, c, ldc, rwork, info) ZBDSQR</p> <h2>Function Documentation</h2> <h3>subroutine cbdsqr (character uplo, integer n, integer ncvt, integer nru, integer ncc, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldvt, * ) vt, integer ldvt, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldc, * ) c, integer ldc, real, dimension( * ) rwork, integer info)</h3>
<p><b>CBDSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CBDSQR computes the singular values and, optionally, the right and/or
!&gt; left singular vectors from the singular value decomposition (SVD) of
!&gt; a real N-by-N (upper or lower) bidiagonal matrix B using the implicit
!&gt; zero-shift QR algorithm.  The SVD of B has the form
!&gt;
!&gt;    B = Q * S * P**H
!&gt;
!&gt; where S is the diagonal matrix of singular values, Q is an orthogonal
!&gt; matrix of left singular vectors, and P is an orthogonal matrix of
!&gt; right singular vectors.  If left singular vectors are requested, this
!&gt; subroutine actually returns U*Q instead of Q, and, if right singular
!&gt; vectors are requested, this subroutine returns P**H*VT instead of
!&gt; P**H, for given complex input matrices U and VT.  When U and VT are
!&gt; the unitary matrices that reduce a general matrix A to bidiagonal
!&gt; form: A = U*B*VT, as computed by CGEBRD, then
!&gt;
!&gt;    A = (U*Q) * S * (P**H*VT)
!&gt;
!&gt; is the SVD of A.  Optionally, the subroutine may also compute Q**H*C
!&gt; for a given complex input matrix C.
!&gt;
!&gt; See  by J. Demmel and W. Kahan,
!&gt; LAPACK Working Note #3 (or SIAM J. Sci. Statist. Comput. vol. 11,
!&gt; no. 5, pp. 873-912, Sept 1990) and
!&gt;  by
!&gt; B. Parlett and V. Fernando, Technical Report CPAM-554, Mathematics
!&gt; Department, University of California at Berkeley, July 1992
!&gt; for a detailed description of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal;
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B.  N &gt;= 0.
!&gt; </pre>
<p><i>NCVT</i></p>

<pre>!&gt;          NCVT is INTEGER
!&gt;          The number of columns of the matrix VT. NCVT &gt;= 0.
!&gt; </pre>
<p><i>NRU</i></p>

<pre>!&gt;          NRU is INTEGER
!&gt;          The number of rows of the matrix U. NRU &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C. NCC &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the bidiagonal matrix B.
!&gt;          On exit, if INFO=0, the singular values of B in decreasing
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the N-1 offdiagonal elements of the bidiagonal
!&gt;          matrix B.
!&gt;          On exit, if INFO = 0, E is destroyed; if INFO &gt; 0, D and E
!&gt;          will contain the diagonal and superdiagonal elements of a
!&gt;          bidiagonal matrix orthogonally equivalent to the one given
!&gt;          as input.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX array, dimension (LDVT, NCVT)
!&gt;          On entry, an N-by-NCVT matrix VT.
!&gt;          On exit, VT is overwritten by P**H * VT.
!&gt;          Not referenced if NCVT = 0.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.
!&gt;          LDVT &gt;= max(1,N) if NCVT &gt; 0; LDVT &gt;= 1 if NCVT = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU, N)
!&gt;          On entry, an NRU-by-N matrix U.
!&gt;          On exit, U is overwritten by U * Q.
!&gt;          Not referenced if NRU = 0.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= max(1,NRU).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC, NCC)
!&gt;          On entry, an N-by-NCC matrix C.
!&gt;          On exit, C is overwritten by Q**H * C.
!&gt;          Not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,N) if NCC &gt; 0; LDC &gt;=1 if NCC = 0.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (LRWORK)
!&gt;          LRWORK = 4*N, if NCVT = NRU = NCC = 0, and
!&gt;          LRWORK = 4*(N-1), otherwise
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm did not converge; D and E contain the
!&gt;                elements of a bidiagonal matrix which is orthogonally
!&gt;                similar to the input matrix B;  if INFO = i, i
!&gt;                elements of E have not converged to zero.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  REAL, default = max(10,min(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          If it is positive, TOLMUL*EPS is the desired relative
!&gt;             precision in the computed singular values.
!&gt;          If it is negative, abs(TOLMUL*EPS*sigma_max) is the
!&gt;             desired absolute accuracy in the computed singular
!&gt;             values (corresponds to relative accuracy
!&gt;             abs(TOLMUL*EPS) in the largest singular value.
!&gt;          abs(TOLMUL) should be between 1 and 1/EPS, and preferably
!&gt;             between 10 (for fast convergence) and .1/EPS
!&gt;             (for there to be some accuracy in the results).
!&gt;          Default is to lose at either one eighth or 2 of the
!&gt;             available decimal digits in each computed singular value
!&gt;             (whichever is smaller).
!&gt;
!&gt;  MAXITR  INTEGER, default = 6
!&gt;          MAXITR controls the maximum number of passes of the
!&gt;          algorithm through its inner loop. The algorithms stops
!&gt;          (and so fails to converge) if the number of passes
!&gt;          through the inner loop exceeds MAXITR*N**2.
!&gt;
!&gt; </pre> <p><b>Note:</b></p> 

<pre>!&gt;  Bug report from Cezary Dendek.
!&gt;  On November 3rd 2023, the INTEGER variable MAXIT = MAXITR*N**2 is
!&gt;  removed since it can overflow pretty easily (for N larger or equal
!&gt;  than 18,919). We instead use MAXITDIVN = MAXITR*N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dbdsqr (character uplo, integer n, integer ncvt, integer nru, integer ncc, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer info)</h3>
<p><b>DBDSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DBDSQR computes the singular values and, optionally, the right and/or
!&gt; left singular vectors from the singular value decomposition (SVD) of
!&gt; a real N-by-N (upper or lower) bidiagonal matrix B using the implicit
!&gt; zero-shift QR algorithm.  The SVD of B has the form
!&gt;
!&gt;    B = Q * S * P**T
!&gt;
!&gt; where S is the diagonal matrix of singular values, Q is an orthogonal
!&gt; matrix of left singular vectors, and P is an orthogonal matrix of
!&gt; right singular vectors.  If left singular vectors are requested, this
!&gt; subroutine actually returns U*Q instead of Q, and, if right singular
!&gt; vectors are requested, this subroutine returns P**T*VT instead of
!&gt; P**T, for given real input matrices U and VT.  When U and VT are the
!&gt; orthogonal matrices that reduce a general matrix A to bidiagonal
!&gt; form:  A = U*B*VT, as computed by DGEBRD, then
!&gt;
!&gt;    A = (U*Q) * S * (P**T*VT)
!&gt;
!&gt; is the SVD of A.  Optionally, the subroutine may also compute Q**T*C
!&gt; for a given real input matrix C.
!&gt;
!&gt; See  by J. Demmel and W. Kahan,
!&gt; LAPACK Working Note #3 (or SIAM J. Sci. Statist. Comput. vol. 11,
!&gt; no. 5, pp. 873-912, Sept 1990) and
!&gt;  by
!&gt; B. Parlett and V. Fernando, Technical Report CPAM-554, Mathematics
!&gt; Department, University of California at Berkeley, July 1992
!&gt; for a detailed description of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal;
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B.  N &gt;= 0.
!&gt; </pre>
<p><i>NCVT</i></p>

<pre>!&gt;          NCVT is INTEGER
!&gt;          The number of columns of the matrix VT. NCVT &gt;= 0.
!&gt; </pre>
<p><i>NRU</i></p>

<pre>!&gt;          NRU is INTEGER
!&gt;          The number of rows of the matrix U. NRU &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C. NCC &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the bidiagonal matrix B.
!&gt;          On exit, if INFO=0, the singular values of B in decreasing
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the N-1 offdiagonal elements of the bidiagonal
!&gt;          matrix B.
!&gt;          On exit, if INFO = 0, E is destroyed; if INFO &gt; 0, D and E
!&gt;          will contain the diagonal and superdiagonal elements of a
!&gt;          bidiagonal matrix orthogonally equivalent to the one given
!&gt;          as input.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT, NCVT)
!&gt;          On entry, an N-by-NCVT matrix VT.
!&gt;          On exit, VT is overwritten by P**T * VT.
!&gt;          Not referenced if NCVT = 0.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.
!&gt;          LDVT &gt;= max(1,N) if NCVT &gt; 0; LDVT &gt;= 1 if NCVT = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU, N)
!&gt;          On entry, an NRU-by-N matrix U.
!&gt;          On exit, U is overwritten by U * Q.
!&gt;          Not referenced if NRU = 0.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= max(1,NRU).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC, NCC)
!&gt;          On entry, an N-by-NCC matrix C.
!&gt;          On exit, C is overwritten by Q**T * C.
!&gt;          Not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,N) if NCC &gt; 0; LDC &gt;=1 if NCC = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt;          LWORK = 4*N, if NCVT = NRU = NCC = 0, and
!&gt;          LWORK = 4*(N-1), otherwise
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:
!&gt;             if NCVT = NRU = NCC = 0,
!&gt;                = 1, a split was marked by a positive value in E
!&gt;                = 2, current block of Z not diagonalized after 30*N
!&gt;                     iterations (in inner while loop)
!&gt;                = 3, termination criterion of outer while loop not met
!&gt;                     (program created more than N unreduced blocks)
!&gt;             else NCVT = NRU = NCC = 0,
!&gt;                   the algorithm did not converge; D and E contain the
!&gt;                   elements of a bidiagonal matrix which is orthogonally
!&gt;                   similar to the input matrix B;  if INFO = i, i
!&gt;                   elements of E have not converged to zero.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  DOUBLE PRECISION, default = max(10,min(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          If it is positive, TOLMUL*EPS is the desired relative
!&gt;             precision in the computed singular values.
!&gt;          If it is negative, abs(TOLMUL*EPS*sigma_max) is the
!&gt;             desired absolute accuracy in the computed singular
!&gt;             values (corresponds to relative accuracy
!&gt;             abs(TOLMUL*EPS) in the largest singular value.
!&gt;          abs(TOLMUL) should be between 1 and 1/EPS, and preferably
!&gt;             between 10 (for fast convergence) and .1/EPS
!&gt;             (for there to be some accuracy in the results).
!&gt;          Default is to lose at either one eighth or 2 of the
!&gt;             available decimal digits in each computed singular value
!&gt;             (whichever is smaller).
!&gt;
!&gt;  MAXITR  INTEGER, default = 6
!&gt;          MAXITR controls the maximum number of passes of the
!&gt;          algorithm through its inner loop. The algorithms stops
!&gt;          (and so fails to converge) if the number of passes
!&gt;          through the inner loop exceeds MAXITR*N**2.
!&gt;
!&gt; </pre> <p><b>Note:</b></p> 

<pre>!&gt;  Bug report from Cezary Dendek.
!&gt;  On March 23rd 2017, the INTEGER variable MAXIT = MAXITR*N**2 is
!&gt;  removed since it can overflow pretty easily (for N larger or equal
!&gt;  than 18,919). We instead use MAXITDIVN = MAXITR*N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sbdsqr (character uplo, integer n, integer ncvt, integer nru, integer ncc, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer info)</h3>
<p><b>SBDSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SBDSQR computes the singular values and, optionally, the right and/or
!&gt; left singular vectors from the singular value decomposition (SVD) of
!&gt; a real N-by-N (upper or lower) bidiagonal matrix B using the implicit
!&gt; zero-shift QR algorithm.  The SVD of B has the form
!&gt;
!&gt;    B = Q * S * P**T
!&gt;
!&gt; where S is the diagonal matrix of singular values, Q is an orthogonal
!&gt; matrix of left singular vectors, and P is an orthogonal matrix of
!&gt; right singular vectors.  If left singular vectors are requested, this
!&gt; subroutine actually returns U*Q instead of Q, and, if right singular
!&gt; vectors are requested, this subroutine returns P**T*VT instead of
!&gt; P**T, for given real input matrices U and VT.  When U and VT are the
!&gt; orthogonal matrices that reduce a general matrix A to bidiagonal
!&gt; form:  A = U*B*VT, as computed by SGEBRD, then
!&gt;
!&gt;    A = (U*Q) * S * (P**T*VT)
!&gt;
!&gt; is the SVD of A.  Optionally, the subroutine may also compute Q**T*C
!&gt; for a given real input matrix C.
!&gt;
!&gt; See  by J. Demmel and W. Kahan,
!&gt; LAPACK Working Note #3 (or SIAM J. Sci. Statist. Comput. vol. 11,
!&gt; no. 5, pp. 873-912, Sept 1990) and
!&gt;  by
!&gt; B. Parlett and V. Fernando, Technical Report CPAM-554, Mathematics
!&gt; Department, University of California at Berkeley, July 1992
!&gt; for a detailed description of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal;
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B.  N &gt;= 0.
!&gt; </pre>
<p><i>NCVT</i></p>

<pre>!&gt;          NCVT is INTEGER
!&gt;          The number of columns of the matrix VT. NCVT &gt;= 0.
!&gt; </pre>
<p><i>NRU</i></p>

<pre>!&gt;          NRU is INTEGER
!&gt;          The number of rows of the matrix U. NRU &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C. NCC &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the bidiagonal matrix B.
!&gt;          On exit, if INFO=0, the singular values of B in decreasing
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the N-1 offdiagonal elements of the bidiagonal
!&gt;          matrix B.
!&gt;          On exit, if INFO = 0, E is destroyed; if INFO &gt; 0, D and E
!&gt;          will contain the diagonal and superdiagonal elements of a
!&gt;          bidiagonal matrix orthogonally equivalent to the one given
!&gt;          as input.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT, NCVT)
!&gt;          On entry, an N-by-NCVT matrix VT.
!&gt;          On exit, VT is overwritten by P**T * VT.
!&gt;          Not referenced if NCVT = 0.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.
!&gt;          LDVT &gt;= max(1,N) if NCVT &gt; 0; LDVT &gt;= 1 if NCVT = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU, N)
!&gt;          On entry, an NRU-by-N matrix U.
!&gt;          On exit, U is overwritten by U * Q.
!&gt;          Not referenced if NRU = 0.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= max(1,NRU).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC, NCC)
!&gt;          On entry, an N-by-NCC matrix C.
!&gt;          On exit, C is overwritten by Q**T * C.
!&gt;          Not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,N) if NCC &gt; 0; LDC &gt;=1 if NCC = 0.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt;          LWORK = 4*N, if NCVT = NRU = NCC = 0, and
!&gt;          LWORK = 4*(N-1), otherwise
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:
!&gt;             if NCVT = NRU = NCC = 0,
!&gt;                = 1, a split was marked by a positive value in E
!&gt;                = 2, current block of Z not diagonalized after 30*N
!&gt;                     iterations (in inner while loop)
!&gt;                = 3, termination criterion of outer while loop not met
!&gt;                     (program created more than N unreduced blocks)
!&gt;             else NCVT = NRU = NCC = 0,
!&gt;                   the algorithm did not converge; D and E contain the
!&gt;                   elements of a bidiagonal matrix which is orthogonally
!&gt;                   similar to the input matrix B;  if INFO = i, i
!&gt;                   elements of E have not converged to zero.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  REAL, default = max(10,min(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          If it is positive, TOLMUL*EPS is the desired relative
!&gt;             precision in the computed singular values.
!&gt;          If it is negative, abs(TOLMUL*EPS*sigma_max) is the
!&gt;             desired absolute accuracy in the computed singular
!&gt;             values (corresponds to relative accuracy
!&gt;             abs(TOLMUL*EPS) in the largest singular value.
!&gt;          abs(TOLMUL) should be between 1 and 1/EPS, and preferably
!&gt;             between 10 (for fast convergence) and .1/EPS
!&gt;             (for there to be some accuracy in the results).
!&gt;          Default is to lose at either one eighth or 2 of the
!&gt;             available decimal digits in each computed singular value
!&gt;             (whichever is smaller).
!&gt;
!&gt;  MAXITR  INTEGER, default = 6
!&gt;          MAXITR controls the maximum number of passes of the
!&gt;          algorithm through its inner loop. The algorithms stops
!&gt;          (and so fails to converge) if the number of passes
!&gt;          through the inner loop exceeds MAXITR*N**2.
!&gt; </pre> <p><b>Note:</b></p> 

<pre>!&gt;  Bug report from Cezary Dendek.
!&gt;  On March 23rd 2017, the INTEGER variable MAXIT = MAXITR*N**2 is
!&gt;  removed since it can overflow pretty easily (for N larger or equal
!&gt;  than 18,919). We instead use MAXITDIVN = MAXITR*N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zbdsqr (character uplo, integer n, integer ncvt, integer nru, integer ncc, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldvt, * ) vt, integer ldvt, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZBDSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZBDSQR computes the singular values and, optionally, the right and/or
!&gt; left singular vectors from the singular value decomposition (SVD) of
!&gt; a real N-by-N (upper or lower) bidiagonal matrix B using the implicit
!&gt; zero-shift QR algorithm.  The SVD of B has the form
!&gt;
!&gt;    B = Q * S * P**H
!&gt;
!&gt; where S is the diagonal matrix of singular values, Q is an orthogonal
!&gt; matrix of left singular vectors, and P is an orthogonal matrix of
!&gt; right singular vectors.  If left singular vectors are requested, this
!&gt; subroutine actually returns U*Q instead of Q, and, if right singular
!&gt; vectors are requested, this subroutine returns P**H*VT instead of
!&gt; P**H, for given complex input matrices U and VT.  When U and VT are
!&gt; the unitary matrices that reduce a general matrix A to bidiagonal
!&gt; form: A = U*B*VT, as computed by ZGEBRD, then
!&gt;
!&gt;    A = (U*Q) * S * (P**H*VT)
!&gt;
!&gt; is the SVD of A.  Optionally, the subroutine may also compute Q**H*C
!&gt; for a given complex input matrix C.
!&gt;
!&gt; See  by J. Demmel and W. Kahan,
!&gt; LAPACK Working Note #3 (or SIAM J. Sci. Statist. Comput. vol. 11,
!&gt; no. 5, pp. 873-912, Sept 1990) and
!&gt;  by
!&gt; B. Parlett and V. Fernando, Technical Report CPAM-554, Mathematics
!&gt; Department, University of California at Berkeley, July 1992
!&gt; for a detailed description of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal;
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B.  N &gt;= 0.
!&gt; </pre>
<p><i>NCVT</i></p>

<pre>!&gt;          NCVT is INTEGER
!&gt;          The number of columns of the matrix VT. NCVT &gt;= 0.
!&gt; </pre>
<p><i>NRU</i></p>

<pre>!&gt;          NRU is INTEGER
!&gt;          The number of rows of the matrix U. NRU &gt;= 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;          The number of columns of the matrix C. NCC &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the bidiagonal matrix B.
!&gt;          On exit, if INFO=0, the singular values of B in decreasing
!&gt;          order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the N-1 offdiagonal elements of the bidiagonal
!&gt;          matrix B.
!&gt;          On exit, if INFO = 0, E is destroyed; if INFO &gt; 0, D and E
!&gt;          will contain the diagonal and superdiagonal elements of a
!&gt;          bidiagonal matrix orthogonally equivalent to the one given
!&gt;          as input.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX*16 array, dimension (LDVT, NCVT)
!&gt;          On entry, an N-by-NCVT matrix VT.
!&gt;          On exit, VT is overwritten by P**H * VT.
!&gt;          Not referenced if NCVT = 0.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.
!&gt;          LDVT &gt;= max(1,N) if NCVT &gt; 0; LDVT &gt;= 1 if NCVT = 0.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU, N)
!&gt;          On entry, an NRU-by-N matrix U.
!&gt;          On exit, U is overwritten by U * Q.
!&gt;          Not referenced if NRU = 0.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= max(1,NRU).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC, NCC)
!&gt;          On entry, an N-by-NCC matrix C.
!&gt;          On exit, C is overwritten by Q**H * C.
!&gt;          Not referenced if NCC = 0.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C.
!&gt;          LDC &gt;= max(1,N) if NCC &gt; 0; LDC &gt;=1 if NCC = 0.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (LRWORK)
!&gt;          LRWORK = 4*N, if NCVT = NRU = NCC = 0, and
!&gt;          LRWORK = 4*(N-1), otherwise
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  the algorithm did not converge; D and E contain the
!&gt;                elements of a bidiagonal matrix which is orthogonally
!&gt;                similar to the input matrix B;  if INFO = i, i
!&gt;                elements of E have not converged to zero.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  DOUBLE PRECISION, default = max(10,min(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          If it is positive, TOLMUL*EPS is the desired relative
!&gt;             precision in the computed singular values.
!&gt;          If it is negative, abs(TOLMUL*EPS*sigma_max) is the
!&gt;             desired absolute accuracy in the computed singular
!&gt;             values (corresponds to relative accuracy
!&gt;             abs(TOLMUL*EPS) in the largest singular value.
!&gt;          abs(TOLMUL) should be between 1 and 1/EPS, and preferably
!&gt;             between 10 (for fast convergence) and .1/EPS
!&gt;             (for there to be some accuracy in the results).
!&gt;          Default is to lose at either one eighth or 2 of the
!&gt;             available decimal digits in each computed singular value
!&gt;             (whichever is smaller).
!&gt;
!&gt;  MAXITR  INTEGER, default = 6
!&gt;          MAXITR controls the maximum number of passes of the
!&gt;          algorithm through its inner loop. The algorithms stops
!&gt;          (and so fails to converge) if the number of passes
!&gt;          through the inner loop exceeds MAXITR*N**2.
!&gt;
!&gt; </pre> <p><b>Note:</b></p> 

<pre>!&gt;  Bug report from Cezary Dendek.
!&gt;  On November 3rd 2023, the INTEGER variable MAXIT = MAXITR*N**2 is
!&gt;  removed since it can overflow pretty easily (for N larger or equal
!&gt;  than 18,919). We instead use MAXITDIVN = MAXITR*N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
