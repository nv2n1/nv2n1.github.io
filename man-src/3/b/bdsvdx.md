---
title: "bdsvdx(3)"
name: "bdsvdx"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bdsvdx/"
description: "bdsvdx – bdsvdx: bidiagonal SVD, bisection"
---

<p>bdsvdx – bdsvdx: bidiagonal SVD, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dbdsvdx (uplo, jobz, range, n, d, e, vl, vu, il, iu, ns, s, z, ldz, work, iwork, info) DBDSVDX subroutine sbdsvdx (uplo, jobz, range, n, d, e, vl, vu, il, iu, ns, s, z, ldz, work, iwork, info) SBDSVDX</p> <h2>Function Documentation</h2> <h3>subroutine dbdsvdx (character uplo, character jobz, character range, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision vl, double precision vu, integer il, integer iu, integer ns, double precision, dimension( * ) s, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DBDSVDX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  DBDSVDX computes the singular value decomposition (SVD) of a real
!&gt;  N-by-N (upper or lower) bidiagonal matrix B, B = U * S * VT,
!&gt;  where S is a diagonal matrix with non-negative diagonal elements
!&gt;  (the singular values of B), and U and VT are orthogonal matrices
!&gt;  of left and right singular vectors, respectively.
!&gt;
!&gt;  Given an upper bidiagonal B with diagonal D = [ d_1 d_2 ... d_N ]
!&gt;  and superdiagonal E = [ e_1 e_2 ... e_N-1 ], DBDSVDX computes the
!&gt;  singular value decomposition of B through the eigenvalues and
!&gt;  eigenvectors of the N*2-by-N*2 tridiagonal matrix
!&gt;
!&gt;        |  0  d_1                |
!&gt;        | d_1  0  e_1            |
!&gt;  TGK = |     e_1  0  d_2        |
!&gt;        |         d_2  .   .     |
!&gt;        |              .   .   . |
!&gt;
!&gt;  If (s,u,v) is a singular triplet of B with ||u|| = ||v|| = 1, then
!&gt;  (+/-s,q), ||q|| = 1, are eigenpairs of TGK, with q = P * ( u' +/-v' ) /
!&gt;  sqrt(2) = ( v_1 u_1 v_2 u_2 ... v_n u_n ) / sqrt(2), and
!&gt;  P = [ e_{n+1} e_{1} e_{n+2} e_{2} ... ].
!&gt;
!&gt;  Given a TGK matrix, one can either a) compute -s,-v and change signs
!&gt;  so that the singular values (and corresponding vectors) are already in
!&gt;  descending order (as in DGESVD/DGESDD) or b) compute s,v and reorder
!&gt;  the values (and corresponding vectors). DBDSVDX implements a) by
!&gt;  calling DSTEVX (bisection plus inverse iteration, to be replaced
!&gt;  with a version of the Multiple Relative Robust Representation
!&gt;  algorithm. (See P. Willems and B. Lang, A framework for the MR^3
!&gt;  algorithm: theory and implementation, SIAM J. Sci. Comput.,
!&gt;  35:740-766, 2013.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal;
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute singular values only;
!&gt;          = 'V':  Compute singular values and singular vectors.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all singular values will be found.
!&gt;          = 'V': all singular values in the half-open interval [VL,VU)
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th singular values will be found.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the bidiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (max(1,N-1))
!&gt;          The (n-1) superdiagonal elements of the bidiagonal matrix
!&gt;          B in elements 1 to N-1.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;         VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;         VU is DOUBLE PRECISION
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest singular value to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= min(M,N), if min(M,N) &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest singular value to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= min(M,N), if min(M,N) &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The total number of singular values found.  0 &lt;= NS &lt;= N.
!&gt;          If RANGE = 'A', NS = N, and if RANGE = 'I', NS = IU-IL+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The first NS elements contain the selected singular values in
!&gt;          ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (2*N,K)
!&gt;          If JOBZ = 'V', then if INFO = 0 the first NS columns of Z
!&gt;          contain the singular vectors of the matrix B corresponding to
!&gt;          the selected singular values, with U in rows 1 to N and V
!&gt;          in rows N+1 to N*2, i.e.
!&gt;          Z = [ U ]
!&gt;              [ V ]
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: The user must ensure that at least K = NS+1 columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of
!&gt;          NS is not known in advance and an upper bound must be used.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(2,N*2).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (14*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (12*N)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first NS elements of
!&gt;          IWORK are zero. If INFO &gt; 0, then IWORK contains the indices
!&gt;          of the eigenvectors that failed to converge in DSTEVX.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge
!&gt;                   in DSTEVX. The indices of the eigenvectors
!&gt;                   (as returned by DSTEVX) are stored in the
!&gt;                   array IWORK.
!&gt;                if INFO = N*2 + 1, an internal error occurred.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sbdsvdx (character uplo, character jobz, character range, integer n, real, dimension( * ) d, real, dimension( * ) e, real vl, real vu, integer il, integer iu, integer ns, real, dimension( * ) s, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SBDSVDX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  SBDSVDX computes the singular value decomposition (SVD) of a real
!&gt;  N-by-N (upper or lower) bidiagonal matrix B, B = U * S * VT,
!&gt;  where S is a diagonal matrix with non-negative diagonal elements
!&gt;  (the singular values of B), and U and VT are orthogonal matrices
!&gt;  of left and right singular vectors, respectively.
!&gt;
!&gt;  Given an upper bidiagonal B with diagonal D = [ d_1 d_2 ... d_N ]
!&gt;  and superdiagonal E = [ e_1 e_2 ... e_N-1 ], SBDSVDX computes the
!&gt;  singular value decomposition of B through the eigenvalues and
!&gt;  eigenvectors of the N*2-by-N*2 tridiagonal matrix
!&gt;
!&gt;        |  0  d_1                |
!&gt;        | d_1  0  e_1            |
!&gt;  TGK = |     e_1  0  d_2        |
!&gt;        |         d_2  .   .     |
!&gt;        |              .   .   . |
!&gt;
!&gt;  If (s,u,v) is a singular triplet of B with ||u|| = ||v|| = 1, then
!&gt;  (+/-s,q), ||q|| = 1, are eigenpairs of TGK, with q = P * ( u' +/-v' ) /
!&gt;  sqrt(2) = ( v_1 u_1 v_2 u_2 ... v_n u_n ) / sqrt(2), and
!&gt;  P = [ e_{n+1} e_{1} e_{n+2} e_{2} ... ].
!&gt;
!&gt;  Given a TGK matrix, one can either a) compute -s,-v and change signs
!&gt;  so that the singular values (and corresponding vectors) are already in
!&gt;  descending order (as in SGESVD/SGESDD) or b) compute s,v and reorder
!&gt;  the values (and corresponding vectors). SBDSVDX implements a) by
!&gt;  calling SSTEVX (bisection plus inverse iteration, to be replaced
!&gt;  with a version of the Multiple Relative Robust Representation
!&gt;  algorithm. (See P. Willems and B. Lang, A framework for the MR^3
!&gt;  algorithm: theory and implementation, SIAM J. Sci. Comput.,
!&gt;  35:740-766, 2013.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal;
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>JOBZ</i></p>

<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute singular values only;
!&gt;          = 'V':  Compute singular values and singular vectors.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all singular values will be found.
!&gt;          = 'V': all singular values in the half-open interval [VL,VU)
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th singular values will be found.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the bidiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the bidiagonal matrix B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (max(1,N-1))
!&gt;          The (n-1) superdiagonal elements of the bidiagonal matrix
!&gt;          B in elements 1 to N-1.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;         VL is REAL
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;         VU is REAL
!&gt;          If RANGE='V', the upper bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest singular value to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= min(M,N), if min(M,N) &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest singular value to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= min(M,N), if min(M,N) &gt; 0.
!&gt;          Not referenced if RANGE = 'A' or 'V'.
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The total number of singular values found.  0 &lt;= NS &lt;= N.
!&gt;          If RANGE = 'A', NS = N, and if RANGE = 'I', NS = IU-IL+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The first NS elements contain the selected singular values in
!&gt;          ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (2*N,K)
!&gt;          If JOBZ = 'V', then if INFO = 0 the first NS columns of Z
!&gt;          contain the singular vectors of the matrix B corresponding to
!&gt;          the selected singular values, with U in rows 1 to N and V
!&gt;          in rows N+1 to N*2, i.e.
!&gt;          Z = [ U ]
!&gt;              [ V ]
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt;          Note: The user must ensure that at least K = NS+1 columns are
!&gt;          supplied in the array Z; if RANGE = 'V', the exact value of
!&gt;          NS is not known in advance and an upper bound must be used.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(2,N*2).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (14*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (12*N)
!&gt;          If JOBZ = 'V', then if INFO = 0, the first NS elements of
!&gt;          IWORK are zero. If INFO &gt; 0, then IWORK contains the indices
!&gt;          of the eigenvectors that failed to converge in DSTEVX.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, then i eigenvectors failed to converge
!&gt;                   in SSTEVX. The indices of the eigenvectors
!&gt;                   (as returned by SSTEVX) are stored in the
!&gt;                   array IWORK.
!&gt;                if INFO = N*2 + 1, an internal error occurred.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
