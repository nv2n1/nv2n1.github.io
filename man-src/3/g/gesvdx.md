---
title: "gesvdx(3)"
name: "gesvdx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesvdx/"
description: "gesvdx – gesvdx: SVD, bisection"
---

<p>gesvdx – gesvdx: SVD, bisection</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesvdx (jobu, jobvt, range, m, n, a, lda, vl, vu, il, iu, ns, s, u, ldu, vt, ldvt, work, lwork, rwork, iwork, info) CGESVDX computes the singular value decomposition (SVD) for GE matrices subroutine dgesvdx (jobu, jobvt, range, m, n, a, lda, vl, vu, il, iu, ns, s, u, ldu, vt, ldvt, work, lwork, iwork, info) DGESVDX computes the singular value decomposition (SVD) for GE matrices subroutine sgesvdx (jobu, jobvt, range, m, n, a, lda, vl, vu, il, iu, ns, s, u, ldu, vt, ldvt, work, lwork, iwork, info) SGESVDX computes the singular value decomposition (SVD) for GE matrices subroutine zgesvdx (jobu, jobvt, range, m, n, a, lda, vl, vu, il, iu, ns, s, u, ldu, vt, ldvt, work, lwork, rwork, iwork, info) ZGESVDX computes the singular value decomposition (SVD) for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgesvdx (character jobu, character jobvt, character range, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real vl, real vu, integer il, integer iu, integer ns, real, dimension( * ) s, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldvt, * ) vt, integer ldvt, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> CGESVDX computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  CGESVDX computes the singular value decomposition (SVD) of a complex
!&gt;  M-by-N matrix A, optionally computing the left and/or right singular
!&gt;  vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * transpose(V)
!&gt;
!&gt;  where SIGMA is an M-by-N matrix which is zero except for its
!&gt;  min(m,n) diagonal elements, U is an M-by-M unitary matrix, and
!&gt;  V is an N-by-N unitary matrix.  The diagonal elements of SIGMA
!&gt;  are the singular values of A; they are real and non-negative, and
!&gt;  are returned in descending order.  The first min(m,n) columns of
!&gt;  U and V are the left and right singular vectors of A.
!&gt;
!&gt;  CGESVDX uses an eigenvalue problem for obtaining the SVD, which
!&gt;  allows for the computation of a subset of singular values and
!&gt;  vectors. See SBDSVDX for details.
!&gt;
!&gt;  Note that the routine returns V**T, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'V':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) or as specified by RANGE are returned in
!&gt;                  the array U;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;           Specifies options for computing all or part of the matrix
!&gt;           V**T:
!&gt;           = 'V':  the first min(m,n) rows of V**T (the right singular
!&gt;                   vectors) or as specified by RANGE are returned in
!&gt;                   the array VT;
!&gt;           = 'N':  no rows of V**T (no right singular vectors) are
!&gt;                   computed.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all singular values will be found.
!&gt;          = 'V': all singular values in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th singular values will be found.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the contents of A are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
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
!&gt;          The total number of singular values found,
!&gt;          0 &lt;= NS &lt;= min(M,N).
!&gt;          If RANGE = 'A', NS = min(M,N); if RANGE = 'I', NS = IU-IL+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU,UCOL)
!&gt;          If JOBU = 'V', U contains columns of U (the left singular
!&gt;          vectors, stored columnwise) as specified by RANGE; if
!&gt;          JOBU = 'N', U is not referenced.
!&gt;          Note: The user must ensure that UCOL &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'V', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX array, dimension (LDVT,N)
!&gt;          If JOBVT = 'V', VT contains the rows of V**T (the right singular
!&gt;          vectors, stored rowwise) as specified by RANGE; if JOBVT = 'N',
!&gt;          VT is not referenced.
!&gt;          Note: The user must ensure that LDVT &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'V', LDVT &gt;= NS (see above).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*(MIN(M,N)+4)) for the paths (see
!&gt;          comments inside the code):
!&gt;             - PATH 1  (M much larger than N)
!&gt;             - PATH 1t (N much larger than M)
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*2+MAX(M,N)) for the other paths.
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          LRWORK &gt;= MIN(M,N)*(MIN(M,N)*2+15*MIN(M,N)).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (12*MIN(M,N))
!&gt;          If INFO = 0, the first NS elements of IWORK are zero. If INFO &gt; 0,
!&gt;          then IWORK contains the indices of the eigenvectors that failed
!&gt;          to converge in SBDSVDX/SSTEVX.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;     INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;           &gt; 0:  if INFO = i, then i eigenvectors failed to converge
!&gt;                 in SBDSVDX/SSTEVX.
!&gt;                 if INFO = N*2 + 1, an internal error occurred in
!&gt;                 SBDSVDX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgesvdx (character jobu, character jobvt, character range, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision vl, double precision vu, integer il, integer iu, integer ns, double precision, dimension( * ) s, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DGESVDX computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  DGESVDX computes the singular value decomposition (SVD) of a real
!&gt;  M-by-N matrix A, optionally computing the left and/or right singular
!&gt;  vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * transpose(V)
!&gt;
!&gt;  where SIGMA is an M-by-N matrix which is zero except for its
!&gt;  min(m,n) diagonal elements, U is an M-by-M orthogonal matrix, and
!&gt;  V is an N-by-N orthogonal matrix.  The diagonal elements of SIGMA
!&gt;  are the singular values of A; they are real and non-negative, and
!&gt;  are returned in descending order.  The first min(m,n) columns of
!&gt;  U and V are the left and right singular vectors of A.
!&gt;
!&gt;  DGESVDX uses an eigenvalue problem for obtaining the SVD, which
!&gt;  allows for the computation of a subset of singular values and
!&gt;  vectors. See DBDSVDX for details.
!&gt;
!&gt;  Note that the routine returns V**T, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'V':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) or as specified by RANGE are returned in
!&gt;                  the array U;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;           Specifies options for computing all or part of the matrix
!&gt;           V**T:
!&gt;           = 'V':  the first min(m,n) rows of V**T (the right singular
!&gt;                   vectors) or as specified by RANGE are returned in
!&gt;                   the array VT;
!&gt;           = 'N':  no rows of V**T (no right singular vectors) are
!&gt;                   computed.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all singular values will be found.
!&gt;          = 'V': all singular values in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th singular values will be found.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the contents of A are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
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
!&gt;          The total number of singular values found,
!&gt;          0 &lt;= NS &lt;= min(M,N).
!&gt;          If RANGE = 'A', NS = min(M,N); if RANGE = 'I', NS = IU-IL+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,UCOL)
!&gt;          If JOBU = 'V', U contains columns of U (the left singular
!&gt;          vectors, stored columnwise) as specified by RANGE; if
!&gt;          JOBU = 'N', U is not referenced.
!&gt;          Note: The user must ensure that UCOL &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'V', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT,N)
!&gt;          If JOBVT = 'V', VT contains the rows of V**T (the right singular
!&gt;          vectors, stored rowwise) as specified by RANGE; if JOBVT = 'N',
!&gt;          VT is not referenced.
!&gt;          Note: The user must ensure that LDVT &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'V', LDVT &gt;= NS (see above).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*(MIN(M,N)+4)) for the paths (see
!&gt;          comments inside the code):
!&gt;             - PATH 1  (M much larger than N)
!&gt;             - PATH 1t (N much larger than M)
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*2+MAX(M,N)) for the other paths.
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (12*MIN(M,N))
!&gt;          If INFO = 0, the first NS elements of IWORK are zero. If INFO &gt; 0,
!&gt;          then IWORK contains the indices of the eigenvectors that failed
!&gt;          to converge in DBDSVDX/DSTEVX.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;     INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;           &gt; 0:  if INFO = i, then i eigenvectors failed to converge
!&gt;                 in DBDSVDX/DSTEVX.
!&gt;                 if INFO = N*2 + 1, an internal error occurred in
!&gt;                 DBDSVDX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgesvdx (character jobu, character jobvt, character range, integer m, integer n, real, dimension( lda, * ) a, integer lda, real vl, real vu, integer il, integer iu, integer ns, real, dimension( * ) s, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SGESVDX computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  SGESVDX computes the singular value decomposition (SVD) of a real
!&gt;  M-by-N matrix A, optionally computing the left and/or right singular
!&gt;  vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * transpose(V)
!&gt;
!&gt;  where SIGMA is an M-by-N matrix which is zero except for its
!&gt;  min(m,n) diagonal elements, U is an M-by-M orthogonal matrix, and
!&gt;  V is an N-by-N orthogonal matrix.  The diagonal elements of SIGMA
!&gt;  are the singular values of A; they are real and non-negative, and
!&gt;  are returned in descending order.  The first min(m,n) columns of
!&gt;  U and V are the left and right singular vectors of A.
!&gt;
!&gt;  SGESVDX uses an eigenvalue problem for obtaining the SVD, which
!&gt;  allows for the computation of a subset of singular values and
!&gt;  vectors. See SBDSVDX for details.
!&gt;
!&gt;  Note that the routine returns V**T, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'V':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) or as specified by RANGE are returned in
!&gt;                  the array U;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;           Specifies options for computing all or part of the matrix
!&gt;           V**T:
!&gt;           = 'V':  the first min(m,n) rows of V**T (the right singular
!&gt;                   vectors) or as specified by RANGE are returned in
!&gt;                   the array VT;
!&gt;           = 'N':  no rows of V**T (no right singular vectors) are
!&gt;                   computed.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all singular values will be found.
!&gt;          = 'V': all singular values in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th singular values will be found.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the contents of A are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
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
!&gt;          The total number of singular values found,
!&gt;          0 &lt;= NS &lt;= min(M,N).
!&gt;          If RANGE = 'A', NS = min(M,N); if RANGE = 'I', NS = IU-IL+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,UCOL)
!&gt;          If JOBU = 'V', U contains columns of U (the left singular
!&gt;          vectors, stored columnwise) as specified by RANGE; if
!&gt;          JOBU = 'N', U is not referenced.
!&gt;          Note: The user must ensure that UCOL &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'V', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT,N)
!&gt;          If JOBVT = 'V', VT contains the rows of V**T (the right singular
!&gt;          vectors, stored rowwise) as specified by RANGE; if JOBVT = 'N',
!&gt;          VT is not referenced.
!&gt;          Note: The user must ensure that LDVT &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'V', LDVT &gt;= NS (see above).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*(MIN(M,N)+4)) for the paths (see
!&gt;          comments inside the code):
!&gt;             - PATH 1  (M much larger than N)
!&gt;             - PATH 1t (N much larger than M)
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*2+MAX(M,N)) for the other paths.
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (12*MIN(M,N))
!&gt;          If INFO = 0, the first NS elements of IWORK are zero. If INFO &gt; 0,
!&gt;          then IWORK contains the indices of the eigenvectors that failed
!&gt;          to converge in SBDSVDX/SSTEVX.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;     INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;           &gt; 0:  if INFO = i, then i eigenvectors failed to converge
!&gt;                 in SBDSVDX/SSTEVX.
!&gt;                 if INFO = N*2 + 1, an internal error occurred in
!&gt;                 SBDSVDX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgesvdx (character jobu, character jobvt, character range, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision vl, double precision vu, integer il, integer iu, integer ns, double precision, dimension( * ) s, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldvt, * ) vt, integer ldvt, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> ZGESVDX computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  ZGESVDX computes the singular value decomposition (SVD) of a complex
!&gt;  M-by-N matrix A, optionally computing the left and/or right singular
!&gt;  vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * transpose(V)
!&gt;
!&gt;  where SIGMA is an M-by-N matrix which is zero except for its
!&gt;  min(m,n) diagonal elements, U is an M-by-M unitary matrix, and
!&gt;  V is an N-by-N unitary matrix.  The diagonal elements of SIGMA
!&gt;  are the singular values of A; they are real and non-negative, and
!&gt;  are returned in descending order.  The first min(m,n) columns of
!&gt;  U and V are the left and right singular vectors of A.
!&gt;
!&gt;  ZGESVDX uses an eigenvalue problem for obtaining the SVD, which
!&gt;  allows for the computation of a subset of singular values and
!&gt;  vectors. See DBDSVDX for details.
!&gt;
!&gt;  Note that the routine returns V**T, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'V':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) or as specified by RANGE are returned in
!&gt;                  the array U;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;           Specifies options for computing all or part of the matrix
!&gt;           V**T:
!&gt;           = 'V':  the first min(m,n) rows of V**T (the right singular
!&gt;                   vectors) or as specified by RANGE are returned in
!&gt;                   the array VT;
!&gt;           = 'N':  no rows of V**T (no right singular vectors) are
!&gt;                   computed.
!&gt; </pre>
<p><i>RANGE</i></p>

<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': all singular values will be found.
!&gt;          = 'V': all singular values in the half-open interval (VL,VU]
!&gt;                 will be found.
!&gt;          = 'I': the IL-th through IU-th singular values will be found.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the input matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the input matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the contents of A are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound of the interval to
!&gt;          be searched for singular values. VU &gt; VL.
!&gt;          Not referenced if RANGE = 'A' or 'I'.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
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
!&gt;          The total number of singular values found,
!&gt;          0 &lt;= NS &lt;= min(M,N).
!&gt;          If RANGE = 'A', NS = min(M,N); if RANGE = 'I', NS = IU-IL+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU,UCOL)
!&gt;          If JOBU = 'V', U contains columns of U (the left singular
!&gt;          vectors, stored columnwise) as specified by RANGE; if
!&gt;          JOBU = 'N', U is not referenced.
!&gt;          Note: The user must ensure that UCOL &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'V', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX*16 array, dimension (LDVT,N)
!&gt;          If JOBVT = 'V', VT contains the rows of V**T (the right singular
!&gt;          vectors, stored rowwise) as specified by RANGE; if JOBVT = 'N',
!&gt;          VT is not referenced.
!&gt;          Note: The user must ensure that LDVT &gt;= NS; if RANGE = 'V',
!&gt;          the exact value of NS is not known in advance and an upper
!&gt;          bound must be used.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'V', LDVT &gt;= NS (see above).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*(MIN(M,N)+4)) for the paths (see
!&gt;          comments inside the code):
!&gt;             - PATH 1  (M much larger than N)
!&gt;             - PATH 1t (N much larger than M)
!&gt;          LWORK &gt;= MAX(1,MIN(M,N)*2+MAX(M,N)) for the other paths.
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          LRWORK &gt;= MIN(M,N)*(MIN(M,N)*2+15*MIN(M,N)).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (12*MIN(M,N))
!&gt;          If INFO = 0, the first NS elements of IWORK are zero. If INFO &gt; 0,
!&gt;          then IWORK contains the indices of the eigenvectors that failed
!&gt;          to converge in DBDSVDX/DSTEVX.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;     INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;           &gt; 0:  if INFO = i, then i eigenvectors failed to converge
!&gt;                 in DBDSVDX/DSTEVX.
!&gt;                 if INFO = N*2 + 1, an internal error occurred in
!&gt;                 DBDSVDX
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
