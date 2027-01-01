---
title: "hetrf_rk(3)"
name: "hetrf_rk"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrf_rk/"
description: "hetrf_rk – {he,sy}trf_rk: triangular factor"
---

<p>hetrf_rk – {he,sy}trf_rk: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrf_rk (uplo, n, a, lda, e, ipiv, work, lwork, info) CHETRF_RK computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm). subroutine csytrf_rk (uplo, n, a, lda, e, ipiv, work, lwork, info) CSYTRF_RK computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm). subroutine dsytrf_rk (uplo, n, a, lda, e, ipiv, work, lwork, info) DSYTRF_RK computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm). subroutine ssytrf_rk (uplo, n, a, lda, e, ipiv, work, lwork, info) SSYTRF_RK computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm). subroutine zhetrf_rk (uplo, n, a, lda, e, ipiv, work, lwork, info) ZHETRF_RK computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm). subroutine zsytrf_rk (uplo, n, a, lda, e, ipiv, work, lwork, info) ZSYTRF_RK computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine chetrf_rk (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRF_RK</b> computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CHETRF_RK computes the factorization of a complex Hermitian matrix A
!&gt; using the bounded Bunch-Kaufman (rook) diagonal pivoting method:
!&gt;
!&gt;    A = P*U*D*(U**H)*(P**T) or A = P*L*D*(L**H)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; For more information see Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.
!&gt;            If UPLO = 'U': the leading N-by-N upper triangular part
!&gt;            of A contains the upper triangular part of the matrix A,
!&gt;            and the strictly lower triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;            If UPLO = 'L': the leading N-by-N lower triangular part
!&gt;            of A contains the lower triangular part of the matrix A,
!&gt;            and the strictly upper triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;          On exit, contains:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the Hermitian block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          IPIV describes the permutation matrix P in the factorization
!&gt;          of matrix A as follows. The absolute value of IPIV(k)
!&gt;          represents the index of row and column that were
!&gt;          interchanged with the k-th row and column. The value of UPLO
!&gt;          describes the order in which the interchanges were applied.
!&gt;          Also, the sign of IPIV represents the block structure of
!&gt;          the Hermitian block diagonal matrix D with 1-by-1 or 2-by-2
!&gt;          diagonal blocks which correspond to 1 or 2 interchanges
!&gt;          at each factorization step. For more info see Further
!&gt;          Details section.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned
!&gt;          by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;
!&gt;          &lt; 0: If INFO = -k, the k-th argument had an illegal value
!&gt;
!&gt;          &gt; 0: If INFO = k, the matrix A is singular, because:
!&gt;                 If UPLO = 'U': column k in the upper
!&gt;                 triangular part of A contains all zeros.
!&gt;                 If UPLO = 'L': column k in the lower
!&gt;                 triangular part of A contains all zeros.
!&gt;
!&gt;               Therefore D(k,k) is exactly zero, and superdiagonal
!&gt;               elements of column k of U (or subdiagonal elements of
!&gt;               column k of L ) are all zeros. The factorization has
!&gt;               been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if
!&gt;               it is used to solve a system of equations.
!&gt;
!&gt;               NOTE: INFO only stores the first occurrence of
!&gt;               a singularity, any subsequent occurrence of singularity
!&gt;               is not stored in INFO even though the factorization
!&gt;               always completes.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; TODO: put correct description
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine csytrf_rk (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CSYTRF_RK</b> computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CSYTRF_RK computes the factorization of a complex symmetric matrix A
!&gt; using the bounded Bunch-Kaufman (rook) diagonal pivoting method:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; For more information see Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.
!&gt;            If UPLO = 'U': the leading N-by-N upper triangular part
!&gt;            of A contains the upper triangular part of the matrix A,
!&gt;            and the strictly lower triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;            If UPLO = 'L': the leading N-by-N lower triangular part
!&gt;            of A contains the lower triangular part of the matrix A,
!&gt;            and the strictly upper triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;          On exit, contains:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          IPIV describes the permutation matrix P in the factorization
!&gt;          of matrix A as follows. The absolute value of IPIV(k)
!&gt;          represents the index of row and column that were
!&gt;          interchanged with the k-th row and column. The value of UPLO
!&gt;          describes the order in which the interchanges were applied.
!&gt;          Also, the sign of IPIV represents the block structure of
!&gt;          the symmetric block diagonal matrix D with 1-by-1 or 2-by-2
!&gt;          diagonal blocks which correspond to 1 or 2 interchanges
!&gt;          at each factorization step. For more info see Further
!&gt;          Details section.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension ( MAX(1,LWORK) ).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;=1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned
!&gt;          by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;
!&gt;          &lt; 0: If INFO = -k, the k-th argument had an illegal value
!&gt;
!&gt;          &gt; 0: If INFO = k, the matrix A is singular, because:
!&gt;                 If UPLO = 'U': column k in the upper
!&gt;                 triangular part of A contains all zeros.
!&gt;                 If UPLO = 'L': column k in the lower
!&gt;                 triangular part of A contains all zeros.
!&gt;
!&gt;               Therefore D(k,k) is exactly zero, and superdiagonal
!&gt;               elements of column k of U (or subdiagonal elements of
!&gt;               column k of L ) are all zeros. The factorization has
!&gt;               been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if
!&gt;               it is used to solve a system of equations.
!&gt;
!&gt;               NOTE: INFO only stores the first occurrence of
!&gt;               a singularity, any subsequent occurrence of singularity
!&gt;               is not stored in INFO even though the factorization
!&gt;               always completes.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; TODO: put correct description
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dsytrf_rk (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRF_RK</b> computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; DSYTRF_RK computes the factorization of a real symmetric matrix A
!&gt; using the bounded Bunch-Kaufman (rook) diagonal pivoting method:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; For more information see Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.
!&gt;            If UPLO = 'U': the leading N-by-N upper triangular part
!&gt;            of A contains the upper triangular part of the matrix A,
!&gt;            and the strictly lower triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;            If UPLO = 'L': the leading N-by-N lower triangular part
!&gt;            of A contains the lower triangular part of the matrix A,
!&gt;            and the strictly upper triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;          On exit, contains:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          IPIV describes the permutation matrix P in the factorization
!&gt;          of matrix A as follows. The absolute value of IPIV(k)
!&gt;          represents the index of row and column that were
!&gt;          interchanged with the k-th row and column. The value of UPLO
!&gt;          describes the order in which the interchanges were applied.
!&gt;          Also, the sign of IPIV represents the block structure of
!&gt;          the symmetric block diagonal matrix D with 1-by-1 or 2-by-2
!&gt;          diagonal blocks which correspond to 1 or 2 interchanges
!&gt;          at each factorization step. For more info see Further
!&gt;          Details section.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned
!&gt;          by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;
!&gt;          &lt; 0: If INFO = -k, the k-th argument had an illegal value
!&gt;
!&gt;          &gt; 0: If INFO = k, the matrix A is singular, because:
!&gt;                 If UPLO = 'U': column k in the upper
!&gt;                 triangular part of A contains all zeros.
!&gt;                 If UPLO = 'L': column k in the lower
!&gt;                 triangular part of A contains all zeros.
!&gt;
!&gt;               Therefore D(k,k) is exactly zero, and superdiagonal
!&gt;               elements of column k of U (or subdiagonal elements of
!&gt;               column k of L ) are all zeros. The factorization has
!&gt;               been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if
!&gt;               it is used to solve a system of equations.
!&gt;
!&gt;               NOTE: INFO only stores the first occurrence of
!&gt;               a singularity, any subsequent occurrence of singularity
!&gt;               is not stored in INFO even though the factorization
!&gt;               always completes.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; TODO: put correct description
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine ssytrf_rk (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRF_RK</b> computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; SSYTRF_RK computes the factorization of a real symmetric matrix A
!&gt; using the bounded Bunch-Kaufman (rook) diagonal pivoting method:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; For more information see Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.
!&gt;            If UPLO = 'U': the leading N-by-N upper triangular part
!&gt;            of A contains the upper triangular part of the matrix A,
!&gt;            and the strictly lower triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;            If UPLO = 'L': the leading N-by-N lower triangular part
!&gt;            of A contains the lower triangular part of the matrix A,
!&gt;            and the strictly upper triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;          On exit, contains:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          IPIV describes the permutation matrix P in the factorization
!&gt;          of matrix A as follows. The absolute value of IPIV(k)
!&gt;          represents the index of row and column that were
!&gt;          interchanged with the k-th row and column. The value of UPLO
!&gt;          describes the order in which the interchanges were applied.
!&gt;          Also, the sign of IPIV represents the block structure of
!&gt;          the symmetric block diagonal matrix D with 1-by-1 or 2-by-2
!&gt;          diagonal blocks which correspond to 1 or 2 interchanges
!&gt;          at each factorization step. For more info see Further
!&gt;          Details section.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned
!&gt;          by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;
!&gt;          &lt; 0: If INFO = -k, the k-th argument had an illegal value
!&gt;
!&gt;          &gt; 0: If INFO = k, the matrix A is singular, because:
!&gt;                 If UPLO = 'U': column k in the upper
!&gt;                 triangular part of A contains all zeros.
!&gt;                 If UPLO = 'L': column k in the lower
!&gt;                 triangular part of A contains all zeros.
!&gt;
!&gt;               Therefore D(k,k) is exactly zero, and superdiagonal
!&gt;               elements of column k of U (or subdiagonal elements of
!&gt;               column k of L ) are all zeros. The factorization has
!&gt;               been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if
!&gt;               it is used to solve a system of equations.
!&gt;
!&gt;               NOTE: INFO only stores the first occurrence of
!&gt;               a singularity, any subsequent occurrence of singularity
!&gt;               is not stored in INFO even though the factorization
!&gt;               always completes.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; TODO: put correct description
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zhetrf_rk (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRF_RK</b> computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZHETRF_RK computes the factorization of a complex Hermitian matrix A
!&gt; using the bounded Bunch-Kaufman (rook) diagonal pivoting method:
!&gt;
!&gt;    A = P*U*D*(U**H)*(P**T) or A = P*L*D*(L**H)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; For more information see Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.
!&gt;            If UPLO = 'U': the leading N-by-N upper triangular part
!&gt;            of A contains the upper triangular part of the matrix A,
!&gt;            and the strictly lower triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;            If UPLO = 'L': the leading N-by-N lower triangular part
!&gt;            of A contains the lower triangular part of the matrix A,
!&gt;            and the strictly upper triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;          On exit, contains:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the Hermitian block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          IPIV describes the permutation matrix P in the factorization
!&gt;          of matrix A as follows. The absolute value of IPIV(k)
!&gt;          represents the index of row and column that were
!&gt;          interchanged with the k-th row and column. The value of UPLO
!&gt;          describes the order in which the interchanges were applied.
!&gt;          Also, the sign of IPIV represents the block structure of
!&gt;          the Hermitian block diagonal matrix D with 1-by-1 or 2-by-2
!&gt;          diagonal blocks which correspond to 1 or 2 interchanges
!&gt;          at each factorization step. For more info see Further
!&gt;          Details section.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned
!&gt;          by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;
!&gt;          &lt; 0: If INFO = -k, the k-th argument had an illegal value
!&gt;
!&gt;          &gt; 0: If INFO = k, the matrix A is singular, because:
!&gt;                 If UPLO = 'U': column k in the upper
!&gt;                 triangular part of A contains all zeros.
!&gt;                 If UPLO = 'L': column k in the lower
!&gt;                 triangular part of A contains all zeros.
!&gt;
!&gt;               Therefore D(k,k) is exactly zero, and superdiagonal
!&gt;               elements of column k of U (or subdiagonal elements of
!&gt;               column k of L ) are all zeros. The factorization has
!&gt;               been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if
!&gt;               it is used to solve a system of equations.
!&gt;
!&gt;               NOTE: INFO only stores the first occurrence of
!&gt;               a singularity, any subsequent occurrence of singularity
!&gt;               is not stored in INFO even though the factorization
!&gt;               always completes.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; TODO: put correct description
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zsytrf_rk (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZSYTRF_RK</b> computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (rook) diagonal pivoting method (BLAS3 blocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZSYTRF_RK computes the factorization of a complex symmetric matrix A
!&gt; using the bounded Bunch-Kaufman (rook) diagonal pivoting method:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the blocked version of the algorithm, calling Level 3 BLAS.
!&gt; For more information see Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.
!&gt;            If UPLO = 'U': the leading N-by-N upper triangular part
!&gt;            of A contains the upper triangular part of the matrix A,
!&gt;            and the strictly lower triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;            If UPLO = 'L': the leading N-by-N lower triangular part
!&gt;            of A contains the lower triangular part of the matrix A,
!&gt;            and the strictly upper triangular part of A is not
!&gt;            referenced.
!&gt;
!&gt;          On exit, contains:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          IPIV describes the permutation matrix P in the factorization
!&gt;          of matrix A as follows. The absolute value of IPIV(k)
!&gt;          represents the index of row and column that were
!&gt;          interchanged with the k-th row and column. The value of UPLO
!&gt;          describes the order in which the interchanges were applied.
!&gt;          Also, the sign of IPIV represents the block structure of
!&gt;          the symmetric block diagonal matrix D with 1-by-1 or 2-by-2
!&gt;          diagonal blocks which correspond to 1 or 2 interchanges
!&gt;          at each factorization step. For more info see Further
!&gt;          Details section.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the matrix A(1:N,1:N).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the matrix A(1:N,1:N).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b), always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension ( MAX(1,LWORK) ).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;=1.  For best performance
!&gt;          LWORK &gt;= N*NB, where NB is the block size returned
!&gt;          by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;
!&gt;          &lt; 0: If INFO = -k, the k-th argument had an illegal value
!&gt;
!&gt;          &gt; 0: If INFO = k, the matrix A is singular, because:
!&gt;                 If UPLO = 'U': column k in the upper
!&gt;                 triangular part of A contains all zeros.
!&gt;                 If UPLO = 'L': column k in the lower
!&gt;                 triangular part of A contains all zeros.
!&gt;
!&gt;               Therefore D(k,k) is exactly zero, and superdiagonal
!&gt;               elements of column k of U (or subdiagonal elements of
!&gt;               column k of L ) are all zeros. The factorization has
!&gt;               been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if
!&gt;               it is used to solve a system of equations.
!&gt;
!&gt;               NOTE: INFO only stores the first occurrence of
!&gt;               a singularity, any subsequent occurrence of singularity
!&gt;               is not stored in INFO even though the factorization
!&gt;               always completes.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt; TODO: put correct description
!&gt; </pre> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
