---
title: "bdsdc(3)"
name: "bdsdc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bdsdc/"
description: "bdsdc – bdsdc: bidiagonal SVD, divide and conquer"
---

<p>bdsdc – bdsdc: bidiagonal SVD, divide and conquer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dbdsdc (uplo, compq, n, d, e, u, ldu, vt, ldvt, q, iq, work, iwork, info) DBDSDC subroutine sbdsdc (uplo, compq, n, d, e, u, ldu, vt, ldvt, q, iq, work, iwork, info) SBDSDC</p> <h2>Function Documentation</h2> <h3>subroutine dbdsdc (character uplo, character compq, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( * ) q, integer, dimension( * ) iq, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DBDSDC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DBDSDC computes the singular value decomposition (SVD) of a real
!&gt; N-by-N (upper or lower) bidiagonal matrix B:  B = U * S * VT,
!&gt; using a divide and conquer method, where S is a diagonal matrix
!&gt; with non-negative diagonal elements (the singular values of B), and
!&gt; U and VT are orthogonal matrices of left and right singular vectors,
!&gt; respectively. DBDSDC can be used to compute all singular values,
!&gt; and optionally, singular vectors or singular vectors in compact form.
!&gt;
!&gt; The code currently calls DLASDQ if singular values only are desired.
!&gt; However, it can be slightly modified to compute singular values
!&gt; using the divide and conquer method.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal.
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          Specifies whether singular vectors are to be computed
!&gt;          as follows:
!&gt;          = 'N':  Compute singular values only;
!&gt;          = 'P':  Compute singular values and compute singular
!&gt;                  vectors in compact form;
!&gt;          = 'I':  Compute singular values and singular vectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the n diagonal elements of the bidiagonal matrix B.
!&gt;          On exit, if INFO=0, the singular values of B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the elements of E contain the offdiagonal
!&gt;          elements of the bidiagonal matrix whose SVD is desired.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,N)
!&gt;          If  COMPQ = 'I', then:
!&gt;             On exit, if INFO = 0, U contains the left singular vectors
!&gt;             of the bidiagonal matrix.
!&gt;          For other values of COMPQ, U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1.
!&gt;          If singular vectors are desired, then LDU &gt;= max( 1, N ).
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT,N)
!&gt;          If  COMPQ = 'I', then:
!&gt;             On exit, if INFO = 0, VT**T contains the right singular
!&gt;             vectors of the bidiagonal matrix.
!&gt;          For other values of COMPQ, VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1.
!&gt;          If singular vectors are desired, then LDVT &gt;= max( 1, N ).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ)
!&gt;          If  COMPQ = 'P', then:
!&gt;             On exit, if INFO = 0, Q and IQ contain the left
!&gt;             and right singular vectors in a compact form,
!&gt;             requiring O(N log N) space instead of 2*N**2.
!&gt;             In particular, Q contains all the DOUBLE PRECISION data in
!&gt;             LDQ &gt;= N*(11 + 2*SMLSIZ + 8*INT(LOG_2(N/(SMLSIZ+1))))
!&gt;             words of memory, where SMLSIZ is returned by ILAENV and
!&gt;             is equal to the maximum size of the subproblems at the
!&gt;             bottom of the computation tree (usually about 25).
!&gt;          For other values of COMPQ, Q is not referenced.
!&gt; </pre>
<p><i>IQ</i></p>

<pre>!&gt;          IQ is INTEGER array, dimension (LDIQ)
!&gt;          If  COMPQ = 'P', then:
!&gt;             On exit, if INFO = 0, Q and IQ contain the left
!&gt;             and right singular vectors in a compact form,
!&gt;             requiring O(N log N) space instead of 2*N**2.
!&gt;             In particular, IQ contains all INTEGER data in
!&gt;             LDIQ &gt;= N*(3 + 3*INT(LOG_2(N/(SMLSIZ+1))))
!&gt;             words of memory, where SMLSIZ is returned by ILAENV and
!&gt;             is equal to the maximum size of the subproblems at the
!&gt;             bottom of the computation tree (usually about 25).
!&gt;          For other values of COMPQ, IQ is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          If COMPQ = 'N' then LWORK &gt;= (4 * N).
!&gt;          If COMPQ = 'P' then LWORK &gt;= (6 * N).
!&gt;          If COMPQ = 'I' then LWORK &gt;= (3 * N**2 + 4 * N).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  The algorithm failed to compute a singular value.
!&gt;                The update process of divide and conquer failed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine sbdsdc (character uplo, character compq, integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( * ) q, integer, dimension( * ) iq, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SBDSDC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SBDSDC computes the singular value decomposition (SVD) of a real
!&gt; N-by-N (upper or lower) bidiagonal matrix B:  B = U * S * VT,
!&gt; using a divide and conquer method, where S is a diagonal matrix
!&gt; with non-negative diagonal elements (the singular values of B), and
!&gt; U and VT are orthogonal matrices of left and right singular vectors,
!&gt; respectively. SBDSDC can be used to compute all singular values,
!&gt; and optionally, singular vectors or singular vectors in compact form.
!&gt;
!&gt; The code currently calls SLASDQ if singular values only are desired.
!&gt; However, it can be slightly modified to compute singular values
!&gt; using the divide and conquer method.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  B is upper bidiagonal.
!&gt;          = 'L':  B is lower bidiagonal.
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          Specifies whether singular vectors are to be computed
!&gt;          as follows:
!&gt;          = 'N':  Compute singular values only;
!&gt;          = 'P':  Compute singular values and compute singular
!&gt;                  vectors in compact form;
!&gt;          = 'I':  Compute singular values and singular vectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix B.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the n diagonal elements of the bidiagonal matrix B.
!&gt;          On exit, if INFO=0, the singular values of B.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the elements of E contain the offdiagonal
!&gt;          elements of the bidiagonal matrix whose SVD is desired.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,N)
!&gt;          If  COMPQ = 'I', then:
!&gt;             On exit, if INFO = 0, U contains the left singular vectors
!&gt;             of the bidiagonal matrix.
!&gt;          For other values of COMPQ, U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1.
!&gt;          If singular vectors are desired, then LDU &gt;= max( 1, N ).
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT,N)
!&gt;          If  COMPQ = 'I', then:
!&gt;             On exit, if INFO = 0, VT**T contains the right singular
!&gt;             vectors of the bidiagonal matrix.
!&gt;          For other values of COMPQ, VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1.
!&gt;          If singular vectors are desired, then LDVT &gt;= max( 1, N ).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ)
!&gt;          If  COMPQ = 'P', then:
!&gt;             On exit, if INFO = 0, Q and IQ contain the left
!&gt;             and right singular vectors in a compact form,
!&gt;             requiring O(N log N) space instead of 2*N**2.
!&gt;             In particular, Q contains all the REAL data in
!&gt;             LDQ &gt;= N*(11 + 2*SMLSIZ + 8*INT(LOG_2(N/(SMLSIZ+1))))
!&gt;             words of memory, where SMLSIZ is returned by ILAENV and
!&gt;             is equal to the maximum size of the subproblems at the
!&gt;             bottom of the computation tree (usually about 25).
!&gt;          For other values of COMPQ, Q is not referenced.
!&gt; </pre>
<p><i>IQ</i></p>

<pre>!&gt;          IQ is INTEGER array, dimension (LDIQ)
!&gt;          If  COMPQ = 'P', then:
!&gt;             On exit, if INFO = 0, Q and IQ contain the left
!&gt;             and right singular vectors in a compact form,
!&gt;             requiring O(N log N) space instead of 2*N**2.
!&gt;             In particular, IQ contains all INTEGER data in
!&gt;             LDIQ &gt;= N*(3 + 3*INT(LOG_2(N/(SMLSIZ+1))))
!&gt;             words of memory, where SMLSIZ is returned by ILAENV and
!&gt;             is equal to the maximum size of the subproblems at the
!&gt;             bottom of the computation tree (usually about 25).
!&gt;          For other values of COMPQ, IQ is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          If COMPQ = 'N' then LWORK &gt;= (4 * N).
!&gt;          If COMPQ = 'P' then LWORK &gt;= (6 * N).
!&gt;          If COMPQ = 'I' then LWORK &gt;= (3 * N**2 + 4 * N).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  The algorithm failed to compute a singular value.
!&gt;                The update process of divide and conquer failed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
