---
title: "gesvd(3)"
name: "gesvd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesvd/"
description: "gesvd – gesvd: SVD, QR iteration"
---

<p>gesvd – gesvd: SVD, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesvd (jobu, jobvt, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, rwork, info) CGESVD computes the singular value decomposition (SVD) for GE matrices subroutine dgesvd (jobu, jobvt, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, info) DGESVD computes the singular value decomposition (SVD) for GE matrices subroutine sgesvd (jobu, jobvt, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, info) SGESVD computes the singular value decomposition (SVD) for GE matrices subroutine zgesvd (jobu, jobvt, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, rwork, info) ZGESVD computes the singular value decomposition (SVD) for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgesvd (character jobu, character jobvt, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldvt, * ) vt, integer ldvt, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGESVD computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESVD computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, optionally computing the left and/or right singular
!&gt; vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * conjugate-transpose(V)
!&gt;
!&gt; where SIGMA is an M-by-N matrix which is zero except for its
!&gt; min(m,n) diagonal elements, U is an M-by-M unitary matrix, and
!&gt; V is an N-by-N unitary matrix.  The diagonal elements of SIGMA
!&gt; are the singular values of A; they are real and non-negative, and
!&gt; are returned in descending order.  The first min(m,n) columns of
!&gt; U and V are the left and right singular vectors of A.
!&gt;
!&gt; Note that the routine returns V**H, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U are returned in array U:
!&gt;          = 'S':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are returned in the array U;
!&gt;          = 'O':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix
!&gt;          V**H:
!&gt;          = 'A':  all N rows of V**H are returned in the array VT;
!&gt;          = 'S':  the first min(m,n) rows of V**H (the right singular
!&gt;                  vectors) are returned in the array VT;
!&gt;          = 'O':  the first min(m,n) rows of V**H (the right singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no rows of V**H (no right singular vectors) are
!&gt;                  computed.
!&gt;
!&gt;          JOBVT and JOBU cannot both be 'O'.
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
!&gt;          On exit,
!&gt;          if JOBU = 'O',  A is overwritten with the first min(m,n)
!&gt;                          columns of U (the left singular vectors,
!&gt;                          stored columnwise);
!&gt;          if JOBVT = 'O', A is overwritten with the first min(m,n)
!&gt;                          rows of V**H (the right singular vectors,
!&gt;                          stored rowwise);
!&gt;          if JOBU .ne. 'O' and JOBVT .ne. 'O', the contents of A
!&gt;                          are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU,UCOL)
!&gt;          (LDU,M) if JOBU = 'A' or (LDU,min(M,N)) if JOBU = 'S'.
!&gt;          If JOBU = 'A', U contains the M-by-M unitary matrix U;
!&gt;          if JOBU = 'S', U contains the first min(m,n) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBU = 'N' or 'O', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'S' or 'A', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX array, dimension (LDVT,N)
!&gt;          If JOBVT = 'A', VT contains the N-by-N unitary matrix
!&gt;          V**H;
!&gt;          if JOBVT = 'S', VT contains the first min(m,n) rows of
!&gt;          V**H (the right singular vectors, stored rowwise);
!&gt;          if JOBVT = 'N' or 'O', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'A', LDVT &gt;= N; if JOBVT = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;=  MAX(1,2*MIN(M,N)+MAX(M,N)).
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (5*min(M,N))
!&gt;          On exit, if INFO &gt; 0, RWORK(1:MIN(M,N)-1) contains the
!&gt;          unconverged superdiagonal elements of an upper bidiagonal
!&gt;          matrix B whose diagonal is in S (not necessarily sorted).
!&gt;          B satisfies A = U * B * VT, so it has the same singular
!&gt;          values as A, and singular vectors related by U and VT.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if CBDSQR did not converge, INFO specifies how many
!&gt;                superdiagonals of an intermediate bidiagonal form B
!&gt;                did not converge to zero. See the description of RWORK
!&gt;                above for details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgesvd (character jobu, character jobvt, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGESVD computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESVD computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, optionally computing the left and/or right singular
!&gt; vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * transpose(V)
!&gt;
!&gt; where SIGMA is an M-by-N matrix which is zero except for its
!&gt; min(m,n) diagonal elements, U is an M-by-M orthogonal matrix, and
!&gt; V is an N-by-N orthogonal matrix.  The diagonal elements of SIGMA
!&gt; are the singular values of A; they are real and non-negative, and
!&gt; are returned in descending order.  The first min(m,n) columns of
!&gt; U and V are the left and right singular vectors of A.
!&gt;
!&gt; Note that the routine returns V**T, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U are returned in array U:
!&gt;          = 'S':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are returned in the array U;
!&gt;          = 'O':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix
!&gt;          V**T:
!&gt;          = 'A':  all N rows of V**T are returned in the array VT;
!&gt;          = 'S':  the first min(m,n) rows of V**T (the right singular
!&gt;                  vectors) are returned in the array VT;
!&gt;          = 'O':  the first min(m,n) rows of V**T (the right singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no rows of V**T (no right singular vectors) are
!&gt;                  computed.
!&gt;
!&gt;          JOBVT and JOBU cannot both be 'O'.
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
!&gt;          On exit,
!&gt;          if JOBU = 'O',  A is overwritten with the first min(m,n)
!&gt;                          columns of U (the left singular vectors,
!&gt;                          stored columnwise);
!&gt;          if JOBVT = 'O', A is overwritten with the first min(m,n)
!&gt;                          rows of V**T (the right singular vectors,
!&gt;                          stored rowwise);
!&gt;          if JOBU .ne. 'O' and JOBVT .ne. 'O', the contents of A
!&gt;                          are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,UCOL)
!&gt;          (LDU,M) if JOBU = 'A' or (LDU,min(M,N)) if JOBU = 'S'.
!&gt;          If JOBU = 'A', U contains the M-by-M orthogonal matrix U;
!&gt;          if JOBU = 'S', U contains the first min(m,n) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBU = 'N' or 'O', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'S' or 'A', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT,N)
!&gt;          If JOBVT = 'A', VT contains the N-by-N orthogonal matrix
!&gt;          V**T;
!&gt;          if JOBVT = 'S', VT contains the first min(m,n) rows of
!&gt;          V**T (the right singular vectors, stored rowwise);
!&gt;          if JOBVT = 'N' or 'O', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'A', LDVT &gt;= N; if JOBVT = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt;          if INFO &gt; 0, WORK(2:MIN(M,N)) contains the unconverged
!&gt;          superdiagonal elements of an upper bidiagonal matrix B
!&gt;          whose diagonal is in S (not necessarily sorted). B
!&gt;          satisfies A = U * B * VT, so it has the same singular values
!&gt;          as A, and singular vectors related by U and VT.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= MAX(1,5*MIN(M,N)) for the paths (see comments inside code):
!&gt;             - PATH 1  (M much larger than N, JOBU='N')
!&gt;             - PATH 1t (N much larger than M, JOBVT='N')
!&gt;          LWORK &gt;= MAX(1,3*MIN(M,N) + MAX(M,N),5*MIN(M,N)) for the other paths
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if DBDSQR did not converge, INFO specifies how many
!&gt;                superdiagonals of an intermediate bidiagonal form B
!&gt;                did not converge to zero. See the description of WORK
!&gt;                above for details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgesvd (character jobu, character jobvt, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGESVD computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESVD computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, optionally computing the left and/or right singular
!&gt; vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * transpose(V)
!&gt;
!&gt; where SIGMA is an M-by-N matrix which is zero except for its
!&gt; min(m,n) diagonal elements, U is an M-by-M orthogonal matrix, and
!&gt; V is an N-by-N orthogonal matrix.  The diagonal elements of SIGMA
!&gt; are the singular values of A; they are real and non-negative, and
!&gt; are returned in descending order.  The first min(m,n) columns of
!&gt; U and V are the left and right singular vectors of A.
!&gt;
!&gt; Note that the routine returns V**T, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U are returned in array U:
!&gt;          = 'S':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are returned in the array U;
!&gt;          = 'O':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix
!&gt;          V**T:
!&gt;          = 'A':  all N rows of V**T are returned in the array VT;
!&gt;          = 'S':  the first min(m,n) rows of V**T (the right singular
!&gt;                  vectors) are returned in the array VT;
!&gt;          = 'O':  the first min(m,n) rows of V**T (the right singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no rows of V**T (no right singular vectors) are
!&gt;                  computed.
!&gt;
!&gt;          JOBVT and JOBU cannot both be 'O'.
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
!&gt;          On exit,
!&gt;          if JOBU = 'O',  A is overwritten with the first min(m,n)
!&gt;                          columns of U (the left singular vectors,
!&gt;                          stored columnwise);
!&gt;          if JOBVT = 'O', A is overwritten with the first min(m,n)
!&gt;                          rows of V**T (the right singular vectors,
!&gt;                          stored rowwise);
!&gt;          if JOBU .ne. 'O' and JOBVT .ne. 'O', the contents of A
!&gt;                          are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,UCOL)
!&gt;          (LDU,M) if JOBU = 'A' or (LDU,min(M,N)) if JOBU = 'S'.
!&gt;          If JOBU = 'A', U contains the M-by-M orthogonal matrix U;
!&gt;          if JOBU = 'S', U contains the first min(m,n) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBU = 'N' or 'O', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'S' or 'A', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT,N)
!&gt;          If JOBVT = 'A', VT contains the N-by-N orthogonal matrix
!&gt;          V**T;
!&gt;          if JOBVT = 'S', VT contains the first min(m,n) rows of
!&gt;          V**T (the right singular vectors, stored rowwise);
!&gt;          if JOBVT = 'N' or 'O', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'A', LDVT &gt;= N; if JOBVT = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt;          if INFO &gt; 0, WORK(2:MIN(M,N)) contains the unconverged
!&gt;          superdiagonal elements of an upper bidiagonal matrix B
!&gt;          whose diagonal is in S (not necessarily sorted). B
!&gt;          satisfies A = U * B * VT, so it has the same singular values
!&gt;          as A, and singular vectors related by U and VT.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;= MAX(1,5*MIN(M,N)) for the paths (see comments inside code):
!&gt;             - PATH 1  (M much larger than N, JOBU='N')
!&gt;             - PATH 1t (N much larger than M, JOBVT='N')
!&gt;          LWORK &gt;= MAX(1,3*MIN(M,N)+MAX(M,N),5*MIN(M,N)) for the other paths
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if SBDSQR did not converge, INFO specifies how many
!&gt;                superdiagonals of an intermediate bidiagonal form B
!&gt;                did not converge to zero. See the description of WORK
!&gt;                above for details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgesvd (character jobu, character jobvt, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldvt, * ) vt, integer ldvt, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGESVD computes the singular value decomposition (SVD) for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGESVD computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, optionally computing the left and/or right singular
!&gt; vectors. The SVD is written
!&gt;
!&gt;      A = U * SIGMA * conjugate-transpose(V)
!&gt;
!&gt; where SIGMA is an M-by-N matrix which is zero except for its
!&gt; min(m,n) diagonal elements, U is an M-by-M unitary matrix, and
!&gt; V is an N-by-N unitary matrix.  The diagonal elements of SIGMA
!&gt; are the singular values of A; they are real and non-negative, and
!&gt; are returned in descending order.  The first min(m,n) columns of
!&gt; U and V are the left and right singular vectors of A.
!&gt;
!&gt; Note that the routine returns V**H, not V.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU</i></p>
<pre>!&gt;          JOBU is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U are returned in array U:
!&gt;          = 'S':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are returned in the array U;
!&gt;          = 'O':  the first min(m,n) columns of U (the left singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no columns of U (no left singular vectors) are
!&gt;                  computed.
!&gt; </pre>
<p><i>JOBVT</i></p>

<pre>!&gt;          JOBVT is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix
!&gt;          V**H:
!&gt;          = 'A':  all N rows of V**H are returned in the array VT;
!&gt;          = 'S':  the first min(m,n) rows of V**H (the right singular
!&gt;                  vectors) are returned in the array VT;
!&gt;          = 'O':  the first min(m,n) rows of V**H (the right singular
!&gt;                  vectors) are overwritten on the array A;
!&gt;          = 'N':  no rows of V**H (no right singular vectors) are
!&gt;                  computed.
!&gt;
!&gt;          JOBVT and JOBU cannot both be 'O'.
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
!&gt;          On exit,
!&gt;          if JOBU = 'O',  A is overwritten with the first min(m,n)
!&gt;                          columns of U (the left singular vectors,
!&gt;                          stored columnwise);
!&gt;          if JOBVT = 'O', A is overwritten with the first min(m,n)
!&gt;                          rows of V**H (the right singular vectors,
!&gt;                          stored rowwise);
!&gt;          if JOBU .ne. 'O' and JOBVT .ne. 'O', the contents of A
!&gt;                          are destroyed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The singular values of A, sorted so that S(i) &gt;= S(i+1).
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU,UCOL)
!&gt;          (LDU,M) if JOBU = 'A' or (LDU,min(M,N)) if JOBU = 'S'.
!&gt;          If JOBU = 'A', U contains the M-by-M unitary matrix U;
!&gt;          if JOBU = 'S', U contains the first min(m,n) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBU = 'N' or 'O', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBU = 'S' or 'A', LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX*16 array, dimension (LDVT,N)
!&gt;          If JOBVT = 'A', VT contains the N-by-N unitary matrix
!&gt;          V**H;
!&gt;          if JOBVT = 'S', VT contains the first min(m,n) rows of
!&gt;          V**H (the right singular vectors, stored rowwise);
!&gt;          if JOBVT = 'N' or 'O', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1; if
!&gt;          JOBVT = 'A', LDVT &gt;= N; if JOBVT = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          LWORK &gt;=  MAX(1,2*MIN(M,N)+MAX(M,N)).
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (5*min(M,N))
!&gt;          On exit, if INFO &gt; 0, RWORK(1:MIN(M,N)-1) contains the
!&gt;          unconverged superdiagonal elements of an upper bidiagonal
!&gt;          matrix B whose diagonal is in S (not necessarily sorted).
!&gt;          B satisfies A = U * B * VT, so it has the same singular
!&gt;          values as A, and singular vectors related by U and VT.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if ZBDSQR did not converge, INFO specifies how many
!&gt;                superdiagonals of an intermediate bidiagonal form B
!&gt;                did not converge to zero. See the description of RWORK
!&gt;                above for details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
