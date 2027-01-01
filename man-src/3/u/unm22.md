---
title: "unm22(3)"
name: "unm22"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unm22/"
description: "unm22 – {un,or}m22: multiply by banded Q, step in gghd3"
---

<p>unm22 – {un,or}m22: multiply by banded Q, step in gghd3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunm22 (side, trans, m, n, n1, n2, q, ldq, c, ldc, work, lwork, info) CUNM22 multiplies a general matrix by a banded unitary matrix. subroutine dorm22 (side, trans, m, n, n1, n2, q, ldq, c, ldc, work, lwork, info) DORM22 multiplies a general matrix by a banded orthogonal matrix. subroutine sorm22 (side, trans, m, n, n1, n2, q, ldq, c, ldc, work, lwork, info) SORM22 multiplies a general matrix by a banded orthogonal matrix. subroutine zunm22 (side, trans, m, n, n1, n2, q, ldq, c, ldc, work, lwork, info) ZUNM22 multiplies a general matrix by a banded unitary matrix.</p> <h2>Function Documentation</h2> <h3>subroutine cunm22 (character side, character trans, integer m, integer n, integer n1, integer n2, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldc, * ) c, integer ldc, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNM22</b> multiplies a general matrix by a banded unitary matrix.</p>
<p><b>Purpose</b></p> 

<pre>!&gt;
!&gt;  CUNM22 overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                  SIDE = 'L'     SIDE = 'R'
!&gt;  TRANS = 'N':      Q * C          C * Q
!&gt;  TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt;  where Q is a complex unitary matrix of order NQ, with NQ = M if
!&gt;  SIDE = 'L' and NQ = N if SIDE = 'R'.
!&gt;  The unitary matrix Q processes a 2-by-2 block structure
!&gt;
!&gt;         [  Q11  Q12  ]
!&gt;     Q = [            ]
!&gt;         [  Q21  Q22  ],
!&gt;
!&gt;  where Q12 is an N1-by-N1 lower triangular matrix and Q21 is an
!&gt;  N2-by-N2 upper triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  apply Q (No transpose);
!&gt;          = 'C':  apply Q**H (Conjugate transpose).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>N1</i> <br/> <i>N2</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          N2 is INTEGER
!&gt;          The dimension of Q12 and Q21, respectively. N1, N2 &gt;= 0.
!&gt;          The following requirement must be satisfied:
!&gt;          N1 + N2 = M if SIDE = 'L' and N1 + N2 = N if SIDE = 'R'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension
!&gt;                              (LDQ,M) if SIDE = 'L'
!&gt;                              (LDQ,N) if SIDE = 'R'
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if SIDE = 'L'; LDQ &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= M*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorm22 (character side, character trans, integer m, integer n, integer n1, integer n2, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORM22</b> multiplies a general matrix by a banded orthogonal matrix.</p>
<p><b>Purpose</b></p> 

<pre>!&gt;
!&gt;
!&gt;  DORM22 overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                  SIDE = 'L'     SIDE = 'R'
!&gt;  TRANS = 'N':      Q * C          C * Q
!&gt;  TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt;  where Q is a real orthogonal matrix of order NQ, with NQ = M if
!&gt;  SIDE = 'L' and NQ = N if SIDE = 'R'.
!&gt;  The orthogonal matrix Q processes a 2-by-2 block structure
!&gt;
!&gt;         [  Q11  Q12  ]
!&gt;     Q = [            ]
!&gt;         [  Q21  Q22  ],
!&gt;
!&gt;  where Q12 is an N1-by-N1 lower triangular matrix and Q21 is an
!&gt;  N2-by-N2 upper triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  apply Q (No transpose);
!&gt;          = 'C':  apply Q**T (Conjugate transpose).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>N1</i> <br/> <i>N2</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          N2 is INTEGER
!&gt;          The dimension of Q12 and Q21, respectively. N1, N2 &gt;= 0.
!&gt;          The following requirement must be satisfied:
!&gt;          N1 + N2 = M if SIDE = 'L' and N1 + N2 = N if SIDE = 'R'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension
!&gt;                                       (LDQ,M) if SIDE = 'L'
!&gt;                                       (LDQ,N) if SIDE = 'R'
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if SIDE = 'L'; LDQ &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= M*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorm22 (character side, character trans, integer m, integer n, integer n1, integer n2, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldc, * ) c, integer ldc, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORM22</b> multiplies a general matrix by a banded orthogonal matrix.</p>
<p><b>Purpose</b></p> 

<pre>!&gt;
!&gt;
!&gt;  SORM22 overwrites the general real M-by-N matrix C with
!&gt;
!&gt;                  SIDE = 'L'     SIDE = 'R'
!&gt;  TRANS = 'N':      Q * C          C * Q
!&gt;  TRANS = 'T':      Q**T * C       C * Q**T
!&gt;
!&gt;  where Q is a real orthogonal matrix of order NQ, with NQ = M if
!&gt;  SIDE = 'L' and NQ = N if SIDE = 'R'.
!&gt;  The orthogonal matrix Q processes a 2-by-2 block structure
!&gt;
!&gt;         [  Q11  Q12  ]
!&gt;     Q = [            ]
!&gt;         [  Q21  Q22  ],
!&gt;
!&gt;  where Q12 is an N1-by-N1 lower triangular matrix and Q21 is an
!&gt;  N2-by-N2 upper triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**T from the Left;
!&gt;          = 'R': apply Q or Q**T from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  apply Q (No transpose);
!&gt;          = 'C':  apply Q**T (Conjugate transpose).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>N1</i> <br/> <i>N2</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          N2 is INTEGER
!&gt;          The dimension of Q12 and Q21, respectively. N1, N2 &gt;= 0.
!&gt;          The following requirement must be satisfied:
!&gt;          N1 + N2 = M if SIDE = 'L' and N1 + N2 = N if SIDE = 'R'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension
!&gt;                              (LDQ,M) if SIDE = 'L'
!&gt;                              (LDQ,N) if SIDE = 'R'
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if SIDE = 'L'; LDQ &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= M*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zunm22 (character side, character trans, integer m, integer n, integer n1, integer n2, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldc, * ) c, integer ldc, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNM22</b> multiplies a general matrix by a banded unitary matrix.</p>
<p><b>Purpose</b></p> 

<pre>!&gt;
!&gt;  ZUNM22 overwrites the general complex M-by-N matrix C with
!&gt;
!&gt;                  SIDE = 'L'     SIDE = 'R'
!&gt;  TRANS = 'N':      Q * C          C * Q
!&gt;  TRANS = 'C':      Q**H * C       C * Q**H
!&gt;
!&gt;  where Q is a complex unitary matrix of order NQ, with NQ = M if
!&gt;  SIDE = 'L' and NQ = N if SIDE = 'R'.
!&gt;  The unitary matrix Q processes a 2-by-2 block structure
!&gt;
!&gt;         [  Q11  Q12  ]
!&gt;     Q = [            ]
!&gt;         [  Q21  Q22  ],
!&gt;
!&gt;  where Q12 is an N1-by-N1 lower triangular matrix and Q21 is an
!&gt;  N2-by-N2 upper triangular matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'L': apply Q or Q**H from the Left;
!&gt;          = 'R': apply Q or Q**H from the Right.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          = 'N':  apply Q (No transpose);
!&gt;          = 'C':  apply Q**H (Conjugate transpose).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix C. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix C. N &gt;= 0.
!&gt; </pre>
<p><i>N1</i> <br/> <i>N2</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          N2 is INTEGER
!&gt;          The dimension of Q12 and Q21, respectively. N1, N2 &gt;= 0.
!&gt;          The following requirement must be satisfied:
!&gt;          N1 + N2 = M if SIDE = 'L' and N1 + N2 = N if SIDE = 'R'.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension
!&gt;                              (LDQ,M) if SIDE = 'L'
!&gt;                              (LDQ,N) if SIDE = 'R'
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= max(1,M) if SIDE = 'L'; LDQ &gt;= max(1,N) if SIDE = 'R'.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC,N)
!&gt;          On entry, the M-by-N matrix C.
!&gt;          On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If SIDE = 'L', LWORK &gt;= max(1,N);
!&gt;          if SIDE = 'R', LWORK &gt;= max(1,M).
!&gt;          For optimum performance LWORK &gt;= M*N.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
