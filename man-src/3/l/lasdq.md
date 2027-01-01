---
title: "lasdq(3)"
name: "lasdq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasdq/"
description: "lasdq – lasdq: D&C step: leaf using bdsqr"
---

<p>lasdq – lasdq: D&amp;C step: leaf using bdsqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasdq (uplo, sqre, n, ncvt, nru, ncc, d, e, vt, ldvt, u, ldu, c, ldc, work, info) DLASDQ computes the SVD of a real bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc. subroutine slasdq (uplo, sqre, n, ncvt, nru, ncc, d, e, vt, ldvt, u, ldu, c, ldc, work, info) SLASDQ computes the SVD of a real bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasdq (character uplo, integer sqre, integer n, integer ncvt, integer nru, integer ncc, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLASDQ</b> computes the SVD of a real bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASDQ computes the singular value decomposition (SVD) of a real
!&gt; (upper or lower) bidiagonal matrix with diagonal D and offdiagonal
!&gt; E, accumulating the transformations if desired. Letting B denote
!&gt; the input bidiagonal matrix, the algorithm computes orthogonal
!&gt; matrices Q and P such that B = Q * S * P**T (P**T denotes the transpose
!&gt; of P). The singular values S are overwritten on D.
!&gt;
!&gt; The input matrix U  is changed to U  * Q  if desired.
!&gt; The input matrix VT is changed to P**T * VT if desired.
!&gt; The input matrix C  is changed to Q**T * C  if desired.
!&gt;
!&gt; See  by J. Demmel and W. Kahan,
!&gt; LAPACK Working Note #3, for a detailed description of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;        On entry, UPLO specifies whether the input bidiagonal matrix
!&gt;        is upper or lower bidiagonal, and whether it is square are
!&gt;        not.
!&gt;           UPLO = 'U' or 'u'   B is upper bidiagonal.
!&gt;           UPLO = 'L' or 'l'   B is lower bidiagonal.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;        = 0: then the input matrix is N-by-N.
!&gt;        = 1: then the input matrix is N-by-(N+1) if UPLU = 'U' and
!&gt;             (N+1)-by-N if UPLU = 'L'.
!&gt;
!&gt;        The bidiagonal matrix has
!&gt;        N = NL + NR + 1 rows and
!&gt;        M = N + SQRE &gt;= N columns.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;        On entry, N specifies the number of rows and columns
!&gt;        in the matrix. N must be at least 0.
!&gt; </pre>
<p><i>NCVT</i></p>

<pre>!&gt;          NCVT is INTEGER
!&gt;        On entry, NCVT specifies the number of columns of
!&gt;        the matrix VT. NCVT must be at least 0.
!&gt; </pre>
<p><i>NRU</i></p>

<pre>!&gt;          NRU is INTEGER
!&gt;        On entry, NRU specifies the number of rows of
!&gt;        the matrix U. NRU must be at least 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;        On entry, NCC specifies the number of columns of
!&gt;        the matrix C. NCC must be at least 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;        On entry, D contains the diagonal entries of the
!&gt;        bidiagonal matrix whose SVD is desired. On normal exit,
!&gt;        D contains the singular values in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array.
!&gt;        dimension is (N-1) if SQRE = 0 and N if SQRE = 1.
!&gt;        On entry, the entries of E contain the offdiagonal entries
!&gt;        of the bidiagonal matrix whose SVD is desired. On normal
!&gt;        exit, E will contain 0. If the algorithm does not converge,
!&gt;        D and E will contain the diagonal and superdiagonal entries
!&gt;        of a bidiagonal matrix orthogonally equivalent to the one
!&gt;        given as input.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT, NCVT)
!&gt;        On entry, contains a matrix which on exit has been
!&gt;        premultiplied by P**T, dimension N-by-NCVT if SQRE = 0
!&gt;        and (N+1)-by-NCVT if SQRE = 1 (not referenced if NCVT=0).
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;        On entry, LDVT specifies the leading dimension of VT as
!&gt;        declared in the calling (sub) program. LDVT must be at
!&gt;        least 1. If NCVT is nonzero LDVT must also be at least N.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU, N)
!&gt;        On entry, contains a  matrix which on exit has been
!&gt;        postmultiplied by Q, dimension NRU-by-N if SQRE = 0
!&gt;        and NRU-by-(N+1) if SQRE = 1 (not referenced if NRU=0).
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;        On entry, LDU  specifies the leading dimension of U as
!&gt;        declared in the calling (sub) program. LDU must be at
!&gt;        least max( 1, NRU ) .
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC, NCC)
!&gt;        On entry, contains an N-by-NCC matrix which on exit
!&gt;        has been premultiplied by Q**T  dimension N-by-NCC if SQRE = 0
!&gt;        and (N+1)-by-NCC if SQRE = 1 (not referenced if NCC=0).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;        On entry, LDC  specifies the leading dimension of C as
!&gt;        declared in the calling (sub) program. LDC must be at
!&gt;        least 1. If NCC is nonzero, LDC must also be at least N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt;        Workspace. Only referenced if one of NCVT, NRU, or NCC is
!&gt;        nonzero, and if N is at least 2.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;        On exit, a value of 0 indicates a successful exit.
!&gt;        If INFO &lt; 0, argument number -INFO is illegal.
!&gt;        If INFO &gt; 0, the algorithm did not converge, and INFO
!&gt;        specifies how many superdiagonals did not converge.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasdq (character uplo, integer sqre, integer n, integer ncvt, integer nru, integer ncc, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer info)</h3>
<p><b>SLASDQ</b> computes the SVD of a real bidiagonal matrix with diagonal d and off-diagonal e. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASDQ computes the singular value decomposition (SVD) of a real
!&gt; (upper or lower) bidiagonal matrix with diagonal D and offdiagonal
!&gt; E, accumulating the transformations if desired. Letting B denote
!&gt; the input bidiagonal matrix, the algorithm computes orthogonal
!&gt; matrices Q and P such that B = Q * S * P**T (P**T denotes the transpose
!&gt; of P). The singular values S are overwritten on D.
!&gt;
!&gt; The input matrix U  is changed to U  * Q  if desired.
!&gt; The input matrix VT is changed to P**T * VT if desired.
!&gt; The input matrix C  is changed to Q**T * C  if desired.
!&gt;
!&gt; See  by J. Demmel and W. Kahan,
!&gt; LAPACK Working Note #3, for a detailed description of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;        On entry, UPLO specifies whether the input bidiagonal matrix
!&gt;        is upper or lower bidiagonal, and whether it is square are
!&gt;        not.
!&gt;           UPLO = 'U' or 'u'   B is upper bidiagonal.
!&gt;           UPLO = 'L' or 'l'   B is lower bidiagonal.
!&gt; </pre>
<p><i>SQRE</i></p>

<pre>!&gt;          SQRE is INTEGER
!&gt;        = 0: then the input matrix is N-by-N.
!&gt;        = 1: then the input matrix is N-by-(N+1) if UPLU = 'U' and
!&gt;             (N+1)-by-N if UPLU = 'L'.
!&gt;
!&gt;        The bidiagonal matrix has
!&gt;        N = NL + NR + 1 rows and
!&gt;        M = N + SQRE &gt;= N columns.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;        On entry, N specifies the number of rows and columns
!&gt;        in the matrix. N must be at least 0.
!&gt; </pre>
<p><i>NCVT</i></p>

<pre>!&gt;          NCVT is INTEGER
!&gt;        On entry, NCVT specifies the number of columns of
!&gt;        the matrix VT. NCVT must be at least 0.
!&gt; </pre>
<p><i>NRU</i></p>

<pre>!&gt;          NRU is INTEGER
!&gt;        On entry, NRU specifies the number of rows of
!&gt;        the matrix U. NRU must be at least 0.
!&gt; </pre>
<p><i>NCC</i></p>

<pre>!&gt;          NCC is INTEGER
!&gt;        On entry, NCC specifies the number of columns of
!&gt;        the matrix C. NCC must be at least 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;        On entry, D contains the diagonal entries of the
!&gt;        bidiagonal matrix whose SVD is desired. On normal exit,
!&gt;        D contains the singular values in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array.
!&gt;        dimension is (N-1) if SQRE = 0 and N if SQRE = 1.
!&gt;        On entry, the entries of E contain the offdiagonal entries
!&gt;        of the bidiagonal matrix whose SVD is desired. On normal
!&gt;        exit, E will contain 0. If the algorithm does not converge,
!&gt;        D and E will contain the diagonal and superdiagonal entries
!&gt;        of a bidiagonal matrix orthogonally equivalent to the one
!&gt;        given as input.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT, NCVT)
!&gt;        On entry, contains a matrix which on exit has been
!&gt;        premultiplied by P**T, dimension N-by-NCVT if SQRE = 0
!&gt;        and (N+1)-by-NCVT if SQRE = 1 (not referenced if NCVT=0).
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;        On entry, LDVT specifies the leading dimension of VT as
!&gt;        declared in the calling (sub) program. LDVT must be at
!&gt;        least 1. If NCVT is nonzero LDVT must also be at least N.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU, N)
!&gt;        On entry, contains a  matrix which on exit has been
!&gt;        postmultiplied by Q, dimension NRU-by-N if SQRE = 0
!&gt;        and NRU-by-(N+1) if SQRE = 1 (not referenced if NRU=0).
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;        On entry, LDU  specifies the leading dimension of U as
!&gt;        declared in the calling (sub) program. LDU must be at
!&gt;        least max( 1, NRU ) .
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC, NCC)
!&gt;        On entry, contains an N-by-NCC matrix which on exit
!&gt;        has been premultiplied by Q**T  dimension N-by-NCC if SQRE = 0
!&gt;        and (N+1)-by-NCC if SQRE = 1 (not referenced if NCC=0).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;        On entry, LDC  specifies the leading dimension of C as
!&gt;        declared in the calling (sub) program. LDC must be at
!&gt;        least 1. If NCC is nonzero, LDC must also be at least N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt;        Workspace. Only referenced if one of NCVT, NRU, or NCC is
!&gt;        nonzero, and if N is at least 2.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;        On exit, a value of 0 indicates a successful exit.
!&gt;        If INFO &lt; 0, argument number -INFO is illegal.
!&gt;        If INFO &gt; 0, the algorithm did not converge, and INFO
!&gt;        specifies how many superdiagonals did not converge.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
