---
title: "hetrf_rook(3)"
name: "hetrf_rook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrf_rook/"
description: "hetrf_rook – {he,sy}trf_rook: triangular factor"
---

<p>hetrf_rook – {he,sy}trf_rook: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrf_rook (uplo, n, a, lda, ipiv, work, lwork, info) CHETRF_ROOK computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(blockedalgorithm,callingLevel3BLAS). subroutine csytrf_rook (uplo, n, a, lda, ipiv, work, lwork, info) CSYTRF_ROOK subroutine dsytrf_rook (uplo, n, a, lda, ipiv, work, lwork, info) DSYTRF_ROOK subroutine ssytrf_rook (uplo, n, a, lda, ipiv, work, lwork, info) SSYTRF_ROOK subroutine zhetrf_rook (uplo, n, a, lda, ipiv, work, lwork, info) ZHETRF_ROOK computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(blockedalgorithm,callingLevel3BLAS). subroutine zsytrf_rook (uplo, n, a, lda, ipiv, work, lwork, info) ZSYTRF_ROOK</p> <h2>Function Documentation</h2> <h3>subroutine chetrf_rook (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRF_ROOK</b> computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (blocked algorithm, calling Level 3 BLAS).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRF_ROOK computes the factorization of a complex Hermitian matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method.
!&gt; The form of the factorization is
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is Hermitian and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L (see below for further details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;
!&gt;          If UPLO = 'U':
!&gt;             Only the last KB elements of IPIV are set.
!&gt;
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;             interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             Only the first KB elements of IPIV are set.
!&gt;
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned by ILAENV.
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
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, and division by zero will occur if it
!&gt;                is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**T, where
!&gt;     U = P(n)*U(n)* ... *P(k)U(k)* ...,
!&gt;  i.e., U is a product of terms P(k)*U(k), where k decreases from n to
!&gt;  1 in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and U(k) is a unit upper triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    v    0   )   k-s
!&gt;     U(k) =  (   0    I    0   )   s
!&gt;             (   0    0    I   )   n-k
!&gt;                k-s   s   n-k
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(1:k-1,k).
!&gt;  If s = 2, the upper triangle of D(k) overwrites A(k-1,k-1), A(k-1,k),
!&gt;  and A(k,k), and v overwrites A(1:k-2,k-1:k).
!&gt;
!&gt;  If UPLO = 'L', then A = L*D*L**T, where
!&gt;     L = P(1)*L(1)* ... *P(k)*L(k)* ...,
!&gt;  i.e., L is a product of terms P(k)*L(k), where k increases from 1 to
!&gt;  n in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and L(k) is a unit lower triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    0     0   )  k-1
!&gt;     L(k) =  (   0    I     0   )  s
!&gt;             (   0    v     I   )  n-k-s+1
!&gt;                k-1   s  n-k-s+1
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(k+1:n,k).
!&gt;  If s = 2, the lower triangle of D(k) overwrites A(k,k), A(k+1,k),
!&gt;  and A(k+1,k+1), and v overwrites A(k+2:n,k:k+1).
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine csytrf_rook (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CSYTRF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTRF_ROOK computes the factorization of a complex symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method.
!&gt; The form of the factorization is
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L (see below for further details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;
!&gt;          If UPLO = 'U':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;=1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned by ILAENV.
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
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, and division by zero will occur if it
!&gt;                is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**T, where
!&gt;     U = P(n)*U(n)* ... *P(k)U(k)* ...,
!&gt;  i.e., U is a product of terms P(k)*U(k), where k decreases from n to
!&gt;  1 in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and U(k) is a unit upper triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    v    0   )   k-s
!&gt;     U(k) =  (   0    I    0   )   s
!&gt;             (   0    0    I   )   n-k
!&gt;                k-s   s   n-k
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(1:k-1,k).
!&gt;  If s = 2, the upper triangle of D(k) overwrites A(k-1,k-1), A(k-1,k),
!&gt;  and A(k,k), and v overwrites A(1:k-2,k-1:k).
!&gt;
!&gt;  If UPLO = 'L', then A = L*D*L**T, where
!&gt;     L = P(1)*L(1)* ... *P(k)*L(k)* ...,
!&gt;  i.e., L is a product of terms P(k)*L(k), where k increases from 1 to
!&gt;  n in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and L(k) is a unit lower triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    0     0   )  k-1
!&gt;     L(k) =  (   0    I     0   )  s
!&gt;             (   0    v     I   )  n-k-s+1
!&gt;                k-1   s  n-k-s+1
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(k+1:n,k).
!&gt;  If s = 2, the lower triangle of D(k) overwrites A(k,k), A(k+1,k),
!&gt;  and A(k+1,k+1), and v overwrites A(k+2:n,k:k+1).
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   June 2016, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dsytrf_rook (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRF_ROOK computes the factorization of a real symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method.
!&gt; The form of the factorization is
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L (see below for further details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;
!&gt;          If UPLO = 'U':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned by ILAENV.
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
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, and division by zero will occur if it
!&gt;                is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**T, where
!&gt;     U = P(n)*U(n)* ... *P(k)U(k)* ...,
!&gt;  i.e., U is a product of terms P(k)*U(k), where k decreases from n to
!&gt;  1 in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and U(k) is a unit upper triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    v    0   )   k-s
!&gt;     U(k) =  (   0    I    0   )   s
!&gt;             (   0    0    I   )   n-k
!&gt;                k-s   s   n-k
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(1:k-1,k).
!&gt;  If s = 2, the upper triangle of D(k) overwrites A(k-1,k-1), A(k-1,k),
!&gt;  and A(k,k), and v overwrites A(1:k-2,k-1:k).
!&gt;
!&gt;  If UPLO = 'L', then A = L*D*L**T, where
!&gt;     L = P(1)*L(1)* ... *P(k)*L(k)* ...,
!&gt;  i.e., L is a product of terms P(k)*L(k), where k increases from 1 to
!&gt;  n in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and L(k) is a unit lower triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    0     0   )  k-1
!&gt;     L(k) =  (   0    I     0   )  s
!&gt;             (   0    v     I   )  n-k-s+1
!&gt;                k-1   s  n-k-s+1
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(k+1:n,k).
!&gt;  If s = 2, the lower triangle of D(k) overwrites A(k,k), A(k+1,k),
!&gt;  and A(k+1,k+1), and v overwrites A(k+2:n,k:k+1).
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   April 2012, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine ssytrf_rook (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRF_ROOK computes the factorization of a real symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method.
!&gt; The form of the factorization is
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L (see below for further details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;
!&gt;          If UPLO = 'U':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned by ILAENV.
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
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, and division by zero will occur if it
!&gt;                is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**T, where
!&gt;     U = P(n)*U(n)* ... *P(k)U(k)* ...,
!&gt;  i.e., U is a product of terms P(k)*U(k), where k decreases from n to
!&gt;  1 in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and U(k) is a unit upper triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    v    0   )   k-s
!&gt;     U(k) =  (   0    I    0   )   s
!&gt;             (   0    0    I   )   n-k
!&gt;                k-s   s   n-k
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(1:k-1,k).
!&gt;  If s = 2, the upper triangle of D(k) overwrites A(k-1,k-1), A(k-1,k),
!&gt;  and A(k,k), and v overwrites A(1:k-2,k-1:k).
!&gt;
!&gt;  If UPLO = 'L', then A = L*D*L**T, where
!&gt;     L = P(1)*L(1)* ... *P(k)*L(k)* ...,
!&gt;  i.e., L is a product of terms P(k)*L(k), where k increases from 1 to
!&gt;  n in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and L(k) is a unit lower triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    0     0   )  k-1
!&gt;     L(k) =  (   0    I     0   )  s
!&gt;             (   0    v     I   )  n-k-s+1
!&gt;                k-1   s  n-k-s+1
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(k+1:n,k).
!&gt;  If s = 2, the lower triangle of D(k) overwrites A(k,k), A(k+1,k),
!&gt;  and A(k+1,k+1), and v overwrites A(k+2:n,k:k+1).
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   June 2016, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zhetrf_rook (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRF_ROOK</b> computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (blocked algorithm, calling Level 3 BLAS).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRF_ROOK computes the factorization of a complex Hermitian matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method.
!&gt; The form of the factorization is
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is Hermitian and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L (see below for further details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;
!&gt;          If UPLO = 'U':
!&gt;             Only the last KB elements of IPIV are set.
!&gt;
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;             interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             Only the first KB elements of IPIV are set.
!&gt;
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned by ILAENV.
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
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, and division by zero will occur if it
!&gt;                is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**T, where
!&gt;     U = P(n)*U(n)* ... *P(k)U(k)* ...,
!&gt;  i.e., U is a product of terms P(k)*U(k), where k decreases from n to
!&gt;  1 in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and U(k) is a unit upper triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    v    0   )   k-s
!&gt;     U(k) =  (   0    I    0   )   s
!&gt;             (   0    0    I   )   n-k
!&gt;                k-s   s   n-k
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(1:k-1,k).
!&gt;  If s = 2, the upper triangle of D(k) overwrites A(k-1,k-1), A(k-1,k),
!&gt;  and A(k,k), and v overwrites A(1:k-2,k-1:k).
!&gt;
!&gt;  If UPLO = 'L', then A = L*D*L**T, where
!&gt;     L = P(1)*L(1)* ... *P(k)*L(k)* ...,
!&gt;  i.e., L is a product of terms P(k)*L(k), where k increases from 1 to
!&gt;  n in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and L(k) is a unit lower triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    0     0   )  k-1
!&gt;     L(k) =  (   0    I     0   )  s
!&gt;             (   0    v     I   )  n-k-s+1
!&gt;                k-1   s  n-k-s+1
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(k+1:n,k).
!&gt;  If s = 2, the lower triangle of D(k) overwrites A(k,k), A(k+1,k),
!&gt;  and A(k+1,k+1), and v overwrites A(k+2:n,k:k+1).
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zsytrf_rook (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZSYTRF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTRF_ROOK computes the factorization of a complex symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method.
!&gt; The form of the factorization is
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L (see below for further details).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;
!&gt;          If UPLO = 'U':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;               If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;               were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;               If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;               columns k and -IPIV(k) were interchanged and rows and
!&gt;               columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;=1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned by ILAENV.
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
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, and division by zero will occur if it
!&gt;                is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**T, where
!&gt;     U = P(n)*U(n)* ... *P(k)U(k)* ...,
!&gt;  i.e., U is a product of terms P(k)*U(k), where k decreases from n to
!&gt;  1 in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and U(k) is a unit upper triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    v    0   )   k-s
!&gt;     U(k) =  (   0    I    0   )   s
!&gt;             (   0    0    I   )   n-k
!&gt;                k-s   s   n-k
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(1:k-1,k).
!&gt;  If s = 2, the upper triangle of D(k) overwrites A(k-1,k-1), A(k-1,k),
!&gt;  and A(k,k), and v overwrites A(1:k-2,k-1:k).
!&gt;
!&gt;  If UPLO = 'L', then A = L*D*L**T, where
!&gt;     L = P(1)*L(1)* ... *P(k)*L(k)* ...,
!&gt;  i.e., L is a product of terms P(k)*L(k), where k increases from 1 to
!&gt;  n in steps of 1 or 2, and D is a block diagonal matrix with 1-by-1
!&gt;  and 2-by-2 diagonal blocks D(k).  P(k) is a permutation matrix as
!&gt;  defined by IPIV(k), and L(k) is a unit lower triangular matrix, such
!&gt;  that if the diagonal block D(k) is of order s (s = 1 or 2), then
!&gt;
!&gt;             (   I    0     0   )  k-1
!&gt;     L(k) =  (   0    I     0   )  s
!&gt;             (   0    v     I   )  n-k-s+1
!&gt;                k-1   s  n-k-s+1
!&gt;
!&gt;  If s = 1, D(k) overwrites A(k,k), and v overwrites A(k+1:n,k).
!&gt;  If s = 2, the lower triangle of D(k) overwrites A(k,k), A(k+1,k),
!&gt;  and A(k+1,k+1), and v overwrites A(k+2:n,k:k+1).
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   June 2016, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
