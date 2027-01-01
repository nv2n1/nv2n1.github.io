---
title: "getrf2(3)"
name: "getrf2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrf2/"
description: "getrf2 – getrf2: triangular factor panel, recursive?"
---

<p>getrf2 – getrf2: triangular factor panel, recursive?</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine cgetrf2 (m, n, a, lda, ipiv, info) CGETRF2 recursive subroutine dgetrf2 (m, n, a, lda, ipiv, info) DGETRF2 recursive subroutine sgetrf2 (m, n, a, lda, ipiv, info) SGETRF2 recursive subroutine zgetrf2 (m, n, a, lda, ipiv, info) ZGETRF2</p> <h2>Function Documentation</h2> <h3>recursive subroutine cgetrf2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CGETRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETRF2 computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = min(m,n)/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt;                                       [ A11 ]
!&gt; The subroutine calls itself to factor [ --- ],
!&gt;                                       [ A12 ]
!&gt;                 [ A12 ]
!&gt; do the swaps on [ --- ], solve A12, update A22,
!&gt;                 [ A22 ]
!&gt;
!&gt; then calls itself to factor A22 and do the swaps on A21.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>recursive subroutine dgetrf2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DGETRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETRF2 computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = min(m,n)/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt;                                       [ A11 ]
!&gt; The subroutine calls itself to factor [ --- ],
!&gt;                                       [ A12 ]
!&gt;                 [ A12 ]
!&gt; do the swaps on [ --- ], solve A12, update A22,
!&gt;                 [ A22 ]
!&gt;
!&gt; then calls itself to factor A22 and do the swaps on A21.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>recursive subroutine sgetrf2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SGETRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETRF2 computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = min(m,n)/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt;                                       [ A11 ]
!&gt; The subroutine calls itself to factor [ --- ],
!&gt;                                       [ A12 ]
!&gt;                 [ A12 ]
!&gt; do the swaps on [ --- ], solve A12, update A22,
!&gt;                 [ A22 ]
!&gt;
!&gt; then calls itself to factor A22 and do the swaps on A21.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>recursive subroutine zgetrf2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZGETRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETRF2 computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = min(m,n)/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt;                                       [ A11 ]
!&gt; The subroutine calls itself to factor [ --- ],
!&gt;                                       [ A12 ]
!&gt;                 [ A12 ]
!&gt; do the swaps on [ --- ], solve A12, update A22,
!&gt;                 [ A22 ]
!&gt;
!&gt; then calls itself to factor A22 and do the swaps on A21.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
