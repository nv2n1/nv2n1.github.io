---
title: "hesv_rk(3)"
name: "hesv_rk"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hesv_rk/"
description: "hesv_rk – {he,sy}sv_rk: rook (v3)"
---

<p>hesv_rk – {he,sy}sv_rk: rook (v3)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chesv_rk (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, work, lwork, info) CHESV_RK computes the solution to system of linear equations A * X = B for SY matrices subroutine csysv_rk (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, work, lwork, info) CSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices subroutine dsysv_rk (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, work, lwork, info) DSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices subroutine ssysv_rk (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, work, lwork, info) SSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices subroutine zhesv_rk (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, work, lwork, info) ZHESV_RK computes the solution to system of linear equations A * X = B for SY matrices subroutine zsysv_rk (uplo, n, nrhs, a, lda, e, ipiv, b, ldb, work, lwork, info) ZSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices</p> <h2>Function Documentation</h2> <h3>subroutine chesv_rk (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CHESV_RK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CHESV_RK computes the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N Hermitian matrix
!&gt; and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman (rook) diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = P*U*D*(U**H)*(P**T),  if UPLO = 'U', or
!&gt;    A = P*L*D*(L**H)*(P**T),  if UPLO = 'L',
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; CHETRF_RK is called to compute the factorization of a complex
!&gt; Hermitian matrix.  The factored form of A is then used to solve
!&gt; the system of equations A * X = B by calling BLAS3 routine CHETRS_3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, diagonal of the block diagonal
!&gt;          matrix D and factors U or L  as computed by CHETRF_RK:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          For more info see the description of CHETRF_RK routine.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          On exit, contains the output computed by the factorization
!&gt;          routine CHETRF_RK, i.e. the superdiagonal (or subdiagonal)
!&gt;          elements of the Hermitian block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt;
!&gt;          For more info see the description of CHETRF_RK routine.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by CHETRF_RK.
!&gt;
!&gt;          For more info see the description of CHETRF_RK routine.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension ( MAX(1,LWORK) ).
!&gt;          Work array used in the factorization stage.
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1. For best performance
!&gt;          of factorization stage LWORK &gt;= max(1,N*NB), where NB is
!&gt;          the optimal blocksize for CHETRF_RK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array for factorization stage, returns this value as
!&gt;          the first entry of the WORK array, and no error message
!&gt;          related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine csysv_rk (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CSYSV_RK computes the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix
!&gt; and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman (rook) diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = P*U*D*(U**T)*(P**T),  if UPLO = 'U', or
!&gt;    A = P*L*D*(L**T)*(P**T),  if UPLO = 'L',
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; CSYTRF_RK is called to compute the factorization of a complex
!&gt; symmetric matrix.  The factored form of A is then used to solve
!&gt; the system of equations A * X = B by calling BLAS3 routine CSYTRS_3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, diagonal of the block diagonal
!&gt;          matrix D and factors U or L  as computed by CSYTRF_RK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          For more info see the description of CSYTRF_RK routine.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          On exit, contains the output computed by the factorization
!&gt;          routine CSYTRF_RK, i.e. the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt;
!&gt;          For more info see the description of CSYTRF_RK routine.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by CSYTRF_RK.
!&gt;
!&gt;          For more info see the description of CSYTRF_RK routine.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension ( MAX(1,LWORK) ).
!&gt;          Work array used in the factorization stage.
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1. For best performance
!&gt;          of factorization stage LWORK &gt;= max(1,N*NB), where NB is
!&gt;          the optimal blocksize for CSYTRF_RK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array for factorization stage, returns this value as
!&gt;          the first entry of the WORK array, and no error message
!&gt;          related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dsysv_rk (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; DSYSV_RK computes the solution to a real system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix
!&gt; and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman (rook) diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = P*U*D*(U**T)*(P**T),  if UPLO = 'U', or
!&gt;    A = P*L*D*(L**T)*(P**T),  if UPLO = 'L',
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; DSYTRF_RK is called to compute the factorization of a real
!&gt; symmetric matrix.  The factored form of A is then used to solve
!&gt; the system of equations A * X = B by calling BLAS3 routine DSYTRS_3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, diagonal of the block diagonal
!&gt;          matrix D and factors U or L  as computed by DSYTRF_RK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          For more info see the description of DSYTRF_RK routine.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On exit, contains the output computed by the factorization
!&gt;          routine DSYTRF_RK, i.e. the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt;
!&gt;          For more info see the description of DSYTRF_RK routine.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by DSYTRF_RK.
!&gt;
!&gt;          For more info see the description of DSYTRF_RK routine.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension ( MAX(1,LWORK) ).
!&gt;          Work array used in the factorization stage.
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1. For best performance
!&gt;          of factorization stage LWORK &gt;= max(1,N*NB), where NB is
!&gt;          the optimal blocksize for DSYTRF_RK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array for factorization stage, returns this value as
!&gt;          the first entry of the WORK array, and no error message
!&gt;          related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine ssysv_rk (character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; SSYSV_RK computes the solution to a real system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix
!&gt; and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman (rook) diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = P*U*D*(U**T)*(P**T),  if UPLO = 'U', or
!&gt;    A = P*L*D*(L**T)*(P**T),  if UPLO = 'L',
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; SSYTRF_RK is called to compute the factorization of a real
!&gt; symmetric matrix.  The factored form of A is then used to solve
!&gt; the system of equations A * X = B by calling BLAS3 routine SSYTRS_3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, diagonal of the block diagonal
!&gt;          matrix D and factors U or L  as computed by SSYTRF_RK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          For more info see the description of DSYTRF_RK routine.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On exit, contains the output computed by the factorization
!&gt;          routine DSYTRF_RK, i.e. the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt;
!&gt;          For more info see the description of DSYTRF_RK routine.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by SSYTRF_RK.
!&gt;
!&gt;          For more info see the description of DSYTRF_RK routine.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension ( MAX(1,LWORK) ).
!&gt;          Work array used in the factorization stage.
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1. For best performance
!&gt;          of factorization stage LWORK &gt;= max(1,N*NB), where NB is
!&gt;          the optimal blocksize for DSYTRF_RK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array for factorization stage, returns this value as
!&gt;          the first entry of the WORK array, and no error message
!&gt;          related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zhesv_rk (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZHESV_RK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZHESV_RK computes the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N Hermitian matrix
!&gt; and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman (rook) diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = P*U*D*(U**H)*(P**T),  if UPLO = 'U', or
!&gt;    A = P*L*D*(L**H)*(P**T),  if UPLO = 'L',
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; ZHETRF_RK is called to compute the factorization of a complex
!&gt; Hermitian matrix.  The factored form of A is then used to solve
!&gt; the system of equations A * X = B by calling BLAS3 routine ZHETRS_3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored:
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, diagonal of the block diagonal
!&gt;          matrix D and factors U or L  as computed by ZHETRF_RK:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          For more info see the description of ZHETRF_RK routine.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          On exit, contains the output computed by the factorization
!&gt;          routine ZHETRF_RK, i.e. the superdiagonal (or subdiagonal)
!&gt;          elements of the Hermitian block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt;
!&gt;          For more info see the description of ZHETRF_RK routine.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by ZHETRF_RK.
!&gt;
!&gt;          For more info see the description of ZHETRF_RK routine.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension ( MAX(1,LWORK) ).
!&gt;          Work array used in the factorization stage.
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1. For best performance
!&gt;          of factorization stage LWORK &gt;= max(1,N*NB), where NB is
!&gt;          the optimal blocksize for ZHETRF_RK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array for factorization stage, returns this value as
!&gt;          the first entry of the WORK array, and no error message
!&gt;          related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  December 2016,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zsysv_rk (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZSYSV_RK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZSYSV_RK computes the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix
!&gt; and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman (rook) diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = P*U*D*(U**T)*(P**T),  if UPLO = 'U', or
!&gt;    A = P*L*D*(L**T)*(P**T),  if UPLO = 'L',
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; ZSYTRF_RK is called to compute the factorization of a complex
!&gt; symmetric matrix.  The factored form of A is then used to solve
!&gt; the system of equations A * X = B by calling BLAS3 routine ZSYTRS_3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored:
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
!&gt;          On exit, if INFO = 0, diagonal of the block diagonal
!&gt;          matrix D and factors U or L  as computed by ZSYTRF_RK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          For more info see the description of ZSYTRF_RK routine.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          On exit, contains the output computed by the factorization
!&gt;          routine ZSYTRF_RK, i.e. the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          NOTE: For 1-by-1 diagonal block D(k), where
!&gt;          1 &lt;= k &lt;= N, the element E(k) is set to 0 in both
!&gt;          UPLO = 'U' or UPLO = 'L' cases.
!&gt;
!&gt;          For more info see the description of ZSYTRF_RK routine.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by ZSYTRF_RK.
!&gt;
!&gt;          For more info see the description of ZSYTRF_RK routine.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension ( MAX(1,LWORK) ).
!&gt;          Work array used in the factorization stage.
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1. For best performance
!&gt;          of factorization stage LWORK &gt;= max(1,N*NB), where NB is
!&gt;          the optimal blocksize for ZSYTRF_RK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the WORK
!&gt;          array for factorization stage, returns this value as
!&gt;          the first entry of the WORK array, and no error message
!&gt;          related to LWORK is issued by XERBLA.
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

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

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
