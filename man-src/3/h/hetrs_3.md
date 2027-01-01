---
title: "hetrs_3(3)"
name: "hetrs_3"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrs_3/"
description: "hetrs_3 – {he,sy}trs_3: solve using factor"
---

<p>hetrs_3 – {he,sy}trs_3: solve using factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrs_3 (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, info) CHETRS_3 subroutine csytrs_3 (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, info) CSYTRS_3 subroutine dsytrs_3 (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, info) DSYTRS_3 subroutine ssytrs_3 (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, info) SSYTRS_3 subroutine zhetrs_3 (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, info) ZHETRS_3 subroutine zsytrs_3 (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, info) ZSYTRS_3</p> <h2>Function Documentation</h2> <h3>subroutine chetrs_3 (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CHETRS_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CHETRS_3 solves a system of linear equations A * X = B with a complex
!&gt; Hermitian matrix A using the factorization computed
!&gt; by CHETRF_RK or CHETRF_BK:
!&gt;
!&gt;    A = P*U*D*(U**H)*(P**T) or A = P*L*D*(L**H)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This algorithm is using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix:
!&gt;          = 'U':  Upper triangular, form is A = P*U*D*(U**H)*(P**T);
!&gt;          = 'L':  Lower triangular, form is A = P*L*D*(L**H)*(P**T).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          Diagonal of the block diagonal matrix D and factors U or L
!&gt;          as computed by CHETRF_RK and CHETRF_BK:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the Hermitian block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is not referenced in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CHETRF_RK or CHETRF_BK.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine csytrs_3 (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CSYTRS_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CSYTRS_3 solves a system of linear equations A * X = B with a complex
!&gt; symmetric matrix A using the factorization computed
!&gt; by CSYTRF_RK or CSYTRF_BK:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This algorithm is using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix:
!&gt;          = 'U':  Upper triangular, form is A = P*U*D*(U**T)*(P**T);
!&gt;          = 'L':  Lower triangular, form is A = P*L*D*(L**T)*(P**T).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          Diagonal of the block diagonal matrix D and factors U or L
!&gt;          as computed by CSYTRF_RK and CSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is not referenced in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSYTRF_RK or CSYTRF_BK.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dsytrs_3 (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DSYTRS_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; DSYTRS_3 solves a system of linear equations A * X = B with a real
!&gt; symmetric matrix A using the factorization computed
!&gt; by DSYTRF_RK or DSYTRF_BK:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This algorithm is using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix:
!&gt;          = 'U':  Upper triangular, form is A = P*U*D*(U**T)*(P**T);
!&gt;          = 'L':  Lower triangular, form is A = P*L*D*(L**T)*(P**T).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          Diagonal of the block diagonal matrix D and factors U or L
!&gt;          as computed by DSYTRF_RK and DSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is not referenced in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSYTRF_RK or DSYTRF_BK.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine ssytrs_3 (character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SSYTRS_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; SSYTRS_3 solves a system of linear equations A * X = B with a real
!&gt; symmetric matrix A using the factorization computed
!&gt; by SSYTRF_RK or SSYTRF_BK:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This algorithm is using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix:
!&gt;          = 'U':  Upper triangular, form is A = P*U*D*(U**T)*(P**T);
!&gt;          = 'L':  Lower triangular, form is A = P*L*D*(L**T)*(P**T).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          Diagonal of the block diagonal matrix D and factors U or L
!&gt;          as computed by SSYTRF_RK and SSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is not referenced in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSYTRF_RK or SSYTRF_BK.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zhetrs_3 (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZHETRS_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZHETRS_3 solves a system of linear equations A * X = B with a complex
!&gt; Hermitian matrix A using the factorization computed
!&gt; by ZHETRF_RK or ZHETRF_BK:
!&gt;
!&gt;    A = P*U*D*(U**H)*(P**T) or A = P*L*D*(L**H)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This algorithm is using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix:
!&gt;          = 'U':  Upper triangular, form is A = P*U*D*(U**H)*(P**T);
!&gt;          = 'L':  Lower triangular, form is A = P*L*D*(L**H)*(P**T).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          Diagonal of the block diagonal matrix D and factors U or L
!&gt;          as computed by ZHETRF_RK and ZHETRF_BK:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the Hermitian block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is not referenced in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZHETRF_RK or ZHETRF_BK.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zsytrs_3 (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZSYTRS_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZSYTRS_3 solves a system of linear equations A * X = B with a complex
!&gt; symmetric matrix A using the factorization computed
!&gt; by ZSYTRF_RK or ZSYTRF_BK:
!&gt;
!&gt;    A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This algorithm is using Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix:
!&gt;          = 'U':  Upper triangular, form is A = P*U*D*(U**T)*(P**T);
!&gt;          = 'L':  Lower triangular, form is A = P*L*D*(L**T)*(P**T).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          Diagonal of the block diagonal matrix D and factors U or L
!&gt;          as computed by ZSYTRF_RK and ZSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is not referenced in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSYTRF_RK or ZSYTRF_BK.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  June 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
