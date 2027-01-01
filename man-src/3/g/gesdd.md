---
title: "gesdd(3)"
name: "gesdd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesdd/"
description: "gesdd – gesdd: SVD, divide and conquer"
---

<p>gesdd – gesdd: SVD, divide and conquer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesdd (jobz, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, rwork, iwork, info) CGESDD subroutine dgesdd (jobz, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, iwork, info) DGESDD subroutine sgesdd (jobz, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, iwork, info) SGESDD subroutine zgesdd (jobz, m, n, a, lda, s, u, ldu, vt, ldvt, work, lwork, rwork, iwork, info) ZGESDD</p> <h2>Function Documentation</h2> <h3>subroutine cgesdd (character jobz, integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, complex, dimension( ldu, * ) u, integer ldu, complex, dimension( ldvt, * ) vt, integer ldvt, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CGESDD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESDD computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, optionally computing the left and/or right singular
!&gt; vectors, by using divide-and-conquer method. The SVD is written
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
!&gt; Note that the routine returns VT = V**H, not V.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U and all N rows of V**H are
!&gt;                  returned in the arrays U and VT;
!&gt;          = 'S':  the first min(M,N) columns of U and the first
!&gt;                  min(M,N) rows of V**H are returned in the arrays U
!&gt;                  and VT;
!&gt;          = 'O':  If M &gt;= N, the first N columns of U are overwritten
!&gt;                  in the array A and all rows of V**H are returned in
!&gt;                  the array VT;
!&gt;                  otherwise, all columns of U are returned in the
!&gt;                  array U and the first M rows of V**H are overwritten
!&gt;                  in the array A;
!&gt;          = 'N':  no columns of U or rows of V**H are computed.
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
!&gt;          if JOBZ = 'O',  A is overwritten with the first N columns
!&gt;                          of U (the left singular vectors, stored
!&gt;                          columnwise) if M &gt;= N;
!&gt;                          A is overwritten with the first M rows
!&gt;                          of V**H (the right singular vectors, stored
!&gt;                          rowwise) otherwise.
!&gt;          if JOBZ .ne. 'O', the contents of A are destroyed.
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
!&gt;          UCOL = M if JOBZ = 'A' or JOBZ = 'O' and M &lt; N;
!&gt;          UCOL = min(M,N) if JOBZ = 'S'.
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &lt; N, U contains the M-by-M
!&gt;          unitary matrix U;
!&gt;          if JOBZ = 'S', U contains the first min(M,N) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBZ = 'O' and M &gt;= N, or JOBZ = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1;
!&gt;          if JOBZ = 'S' or 'A' or JOBZ = 'O' and M &lt; N, LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX array, dimension (LDVT,N)
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, VT contains the
!&gt;          N-by-N unitary matrix V**H;
!&gt;          if JOBZ = 'S', VT contains the first min(M,N) rows of
!&gt;          V**H (the right singular vectors, stored rowwise);
!&gt;          if JOBZ = 'O' and M &lt; N, or JOBZ = 'N', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1;
!&gt;          if JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, LDVT &gt;= N;
!&gt;          if JOBZ = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, a workspace query is assumed.  The optimal
!&gt;          size for the WORK array is calculated and stored in WORK(1),
!&gt;          and no other work except argument checking is performed.
!&gt;
!&gt;          Let mx = max(M,N) and mn = min(M,N).
!&gt;          If JOBZ = 'N', LWORK &gt;= 2*mn + mx.
!&gt;          If JOBZ = 'O', LWORK &gt;= 2*mn*mn + 2*mn + mx.
!&gt;          If JOBZ = 'S', LWORK &gt;=   mn*mn + 3*mn.
!&gt;          If JOBZ = 'A', LWORK &gt;=   mn*mn + 2*mn + mx.
!&gt;          These are not tight minimums in all cases; see comments inside code.
!&gt;          For good performance, LWORK should generally be larger;
!&gt;          a query is recommended.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          Let mx = max(M,N) and mn = min(M,N).
!&gt;          If JOBZ = 'N',    LRWORK &gt;= 5*mn (LAPACK &lt;= 3.6 needs 7*mn);
!&gt;          else if mx &gt;&gt; mn, LRWORK &gt;= 5*mn*mn + 5*mn;
!&gt;          else              LRWORK &gt;= max( 5*mn*mn + 5*mn,
!&gt;                                           2*mx*mn + 2*mn*mn + mn ).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*min(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt;  0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = -4:  if A had a NAN entry.
!&gt;          &gt;  0:  The updating process of SBDSDC did not converge.
!&gt;          =  0:  successful exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine dgesdd (character jobz, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision, dimension( ldu, * ) u, integer ldu, double precision, dimension( ldvt, * ) vt, integer ldvt, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DGESDD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESDD computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, optionally computing the left and right singular
!&gt; vectors.  If singular vectors are desired, it uses a
!&gt; divide-and-conquer algorithm.
!&gt;
!&gt; The SVD is written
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
!&gt; Note that the routine returns VT = V**T, not V.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U and all N rows of V**T are
!&gt;                  returned in the arrays U and VT;
!&gt;          = 'S':  the first min(M,N) columns of U and the first
!&gt;                  min(M,N) rows of V**T are returned in the arrays U
!&gt;                  and VT;
!&gt;          = 'O':  If M &gt;= N, the first N columns of U are overwritten
!&gt;                  on the array A and all rows of V**T are returned in
!&gt;                  the array VT;
!&gt;                  otherwise, all columns of U are returned in the
!&gt;                  array U and the first M rows of V**T are overwritten
!&gt;                  in the array A;
!&gt;          = 'N':  no columns of U or rows of V**T are computed.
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
!&gt;          if JOBZ = 'O',  A is overwritten with the first N columns
!&gt;                          of U (the left singular vectors, stored
!&gt;                          columnwise) if M &gt;= N;
!&gt;                          A is overwritten with the first M rows
!&gt;                          of V**T (the right singular vectors, stored
!&gt;                          rowwise) otherwise.
!&gt;          if JOBZ .ne. 'O', the contents of A are destroyed.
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
!&gt;          UCOL = M if JOBZ = 'A' or JOBZ = 'O' and M &lt; N;
!&gt;          UCOL = min(M,N) if JOBZ = 'S'.
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &lt; N, U contains the M-by-M
!&gt;          orthogonal matrix U;
!&gt;          if JOBZ = 'S', U contains the first min(M,N) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBZ = 'O' and M &gt;= N, or JOBZ = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBZ = 'S' or 'A' or JOBZ = 'O' and M &lt; N, LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is DOUBLE PRECISION array, dimension (LDVT,N)
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, VT contains the
!&gt;          N-by-N orthogonal matrix V**T;
!&gt;          if JOBZ = 'S', VT contains the first min(M,N) rows of
!&gt;          V**T (the right singular vectors, stored rowwise);
!&gt;          if JOBZ = 'O' and M &lt; N, or JOBZ = 'N', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1;
!&gt;          if JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, LDVT &gt;= N;
!&gt;          if JOBZ = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, a workspace query is assumed.  The optimal
!&gt;          size for the WORK array is calculated and stored in WORK(1),
!&gt;          and no other work except argument checking is performed.
!&gt;
!&gt;          Let mx = max(M,N) and mn = min(M,N).
!&gt;          If JOBZ = 'N', LWORK &gt;= 3*mn + max( mx, 7*mn ).
!&gt;          If JOBZ = 'O', LWORK &gt;= 3*mn + max( mx, 5*mn*mn + 4*mn ).
!&gt;          If JOBZ = 'S', LWORK &gt;= 4*mn*mn + 7*mn.
!&gt;          If JOBZ = 'A', LWORK &gt;= 4*mn*mn + 6*mn + mx.
!&gt;          These are not tight minimums in all cases; see comments inside code.
!&gt;          For good performance, LWORK should generally be larger;
!&gt;          a query is recommended.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*min(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt;  0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = -4:  if A had a NAN entry.
!&gt;          &gt;  0:  DBDSDC did not converge, updating process failed.
!&gt;          =  0:  successful exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine sgesdd (character jobz, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real, dimension( ldu, * ) u, integer ldu, real, dimension( ldvt, * ) vt, integer ldvt, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SGESDD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESDD computes the singular value decomposition (SVD) of a real
!&gt; M-by-N matrix A, optionally computing the left and right singular
!&gt; vectors.  If singular vectors are desired, it uses a
!&gt; divide-and-conquer algorithm.
!&gt;
!&gt; The SVD is written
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
!&gt; Note that the routine returns VT = V**T, not V.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U and all N rows of V**T are
!&gt;                  returned in the arrays U and VT;
!&gt;          = 'S':  the first min(M,N) columns of U and the first
!&gt;                  min(M,N) rows of V**T are returned in the arrays U
!&gt;                  and VT;
!&gt;          = 'O':  If M &gt;= N, the first N columns of U are overwritten
!&gt;                  on the array A and all rows of V**T are returned in
!&gt;                  the array VT;
!&gt;                  otherwise, all columns of U are returned in the
!&gt;                  array U and the first M rows of V**T are overwritten
!&gt;                  in the array A;
!&gt;          = 'N':  no columns of U or rows of V**T are computed.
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
!&gt;          if JOBZ = 'O',  A is overwritten with the first N columns
!&gt;                          of U (the left singular vectors, stored
!&gt;                          columnwise) if M &gt;= N;
!&gt;                          A is overwritten with the first M rows
!&gt;                          of V**T (the right singular vectors, stored
!&gt;                          rowwise) otherwise.
!&gt;          if JOBZ .ne. 'O', the contents of A are destroyed.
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
!&gt;          UCOL = M if JOBZ = 'A' or JOBZ = 'O' and M &lt; N;
!&gt;          UCOL = min(M,N) if JOBZ = 'S'.
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &lt; N, U contains the M-by-M
!&gt;          orthogonal matrix U;
!&gt;          if JOBZ = 'S', U contains the first min(M,N) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBZ = 'O' and M &gt;= N, or JOBZ = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1; if
!&gt;          JOBZ = 'S' or 'A' or JOBZ = 'O' and M &lt; N, LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is REAL array, dimension (LDVT,N)
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, VT contains the
!&gt;          N-by-N orthogonal matrix V**T;
!&gt;          if JOBZ = 'S', VT contains the first min(M,N) rows of
!&gt;          V**T (the right singular vectors, stored rowwise);
!&gt;          if JOBZ = 'O' and M &lt; N, or JOBZ = 'N', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1;
!&gt;          if JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, LDVT &gt;= N;
!&gt;          if JOBZ = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK;
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, a workspace query is assumed.  The optimal
!&gt;          size for the WORK array is calculated and stored in WORK(1),
!&gt;          and no other work except argument checking is performed.
!&gt;
!&gt;          Let mx = max(M,N) and mn = min(M,N).
!&gt;          If JOBZ = 'N', LWORK &gt;= 3*mn + max( mx, 7*mn ).
!&gt;          If JOBZ = 'O', LWORK &gt;= 3*mn + max( mx, 5*mn*mn + 4*mn ).
!&gt;          If JOBZ = 'S', LWORK &gt;= 4*mn*mn + 7*mn.
!&gt;          If JOBZ = 'A', LWORK &gt;= 4*mn*mn + 6*mn + mx.
!&gt;          These are not tight minimums in all cases; see comments inside code.
!&gt;          For good performance, LWORK should generally be larger;
!&gt;          a query is recommended.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*min(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt;  0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = -4:  if A had a NAN entry.
!&gt;          &gt;  0:  SBDSDC did not converge, updating process failed.
!&gt;          =  0:  successful exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine zgesdd (character jobz, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, complex*16, dimension( ldu, * ) u, integer ldu, complex*16, dimension( ldvt, * ) vt, integer ldvt, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZGESDD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGESDD computes the singular value decomposition (SVD) of a complex
!&gt; M-by-N matrix A, optionally computing the left and/or right singular
!&gt; vectors, by using divide-and-conquer method. The SVD is written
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
!&gt; Note that the routine returns VT = V**H, not V.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          Specifies options for computing all or part of the matrix U:
!&gt;          = 'A':  all M columns of U and all N rows of V**H are
!&gt;                  returned in the arrays U and VT;
!&gt;          = 'S':  the first min(M,N) columns of U and the first
!&gt;                  min(M,N) rows of V**H are returned in the arrays U
!&gt;                  and VT;
!&gt;          = 'O':  If M &gt;= N, the first N columns of U are overwritten
!&gt;                  in the array A and all rows of V**H are returned in
!&gt;                  the array VT;
!&gt;                  otherwise, all columns of U are returned in the
!&gt;                  array U and the first M rows of V**H are overwritten
!&gt;                  in the array A;
!&gt;          = 'N':  no columns of U or rows of V**H are computed.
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
!&gt;          if JOBZ = 'O',  A is overwritten with the first N columns
!&gt;                          of U (the left singular vectors, stored
!&gt;                          columnwise) if M &gt;= N;
!&gt;                          A is overwritten with the first M rows
!&gt;                          of V**H (the right singular vectors, stored
!&gt;                          rowwise) otherwise.
!&gt;          if JOBZ .ne. 'O', the contents of A are destroyed.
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
!&gt;          UCOL = M if JOBZ = 'A' or JOBZ = 'O' and M &lt; N;
!&gt;          UCOL = min(M,N) if JOBZ = 'S'.
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &lt; N, U contains the M-by-M
!&gt;          unitary matrix U;
!&gt;          if JOBZ = 'S', U contains the first min(M,N) columns of U
!&gt;          (the left singular vectors, stored columnwise);
!&gt;          if JOBZ = 'O' and M &gt;= N, or JOBZ = 'N', U is not referenced.
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;          The leading dimension of the array U.  LDU &gt;= 1;
!&gt;          if JOBZ = 'S' or 'A' or JOBZ = 'O' and M &lt; N, LDU &gt;= M.
!&gt; </pre>
<p><i>VT</i></p>

<pre>!&gt;          VT is COMPLEX*16 array, dimension (LDVT,N)
!&gt;          If JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, VT contains the
!&gt;          N-by-N unitary matrix V**H;
!&gt;          if JOBZ = 'S', VT contains the first min(M,N) rows of
!&gt;          V**H (the right singular vectors, stored rowwise);
!&gt;          if JOBZ = 'O' and M &lt; N, or JOBZ = 'N', VT is not referenced.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER
!&gt;          The leading dimension of the array VT.  LDVT &gt;= 1;
!&gt;          if JOBZ = 'A' or JOBZ = 'O' and M &gt;= N, LDVT &gt;= N;
!&gt;          if JOBZ = 'S', LDVT &gt;= min(M,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1, a workspace query is assumed.  The optimal
!&gt;          size for the WORK array is calculated and stored in WORK(1),
!&gt;          and no other work except argument checking is performed.
!&gt;
!&gt;          Let mx = max(M,N) and mn = min(M,N).
!&gt;          If JOBZ = 'N', LWORK &gt;= 2*mn + mx.
!&gt;          If JOBZ = 'O', LWORK &gt;= 2*mn*mn + 2*mn + mx.
!&gt;          If JOBZ = 'S', LWORK &gt;=   mn*mn + 3*mn.
!&gt;          If JOBZ = 'A', LWORK &gt;=   mn*mn + 2*mn + mx.
!&gt;          These are not tight minimums in all cases; see comments inside code.
!&gt;          For good performance, LWORK should generally be larger;
!&gt;          a query is recommended.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          Let mx = max(M,N) and mn = min(M,N).
!&gt;          If JOBZ = 'N',    LRWORK &gt;= 5*mn (LAPACK &lt;= 3.6 needs 7*mn);
!&gt;          else if mx &gt;&gt; mn, LRWORK &gt;= 5*mn*mn + 5*mn;
!&gt;          else              LRWORK &gt;= max( 5*mn*mn + 5*mn,
!&gt;                                           2*mx*mn + 2*mn*mn + mn ).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (8*min(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt;  0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          = -4:  if A had a NAN entry.
!&gt;          &gt;  0:  The updating process of DBDSDC did not converge.
!&gt;          =  0:  successful exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
