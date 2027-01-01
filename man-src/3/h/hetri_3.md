---
title: "hetri_3(3)"
name: "hetri_3"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetri_3/"
description: "hetri_3 – {he,sy}tri_3: inverse"
---

<p>hetri_3 – {he,sy}tri_3: inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetri_3 (uplo, n, a, lda, e, ipiv, work, lwork, info) CHETRI_3 subroutine csytri_3 (uplo, n, a, lda, e, ipiv, work, lwork, info) CSYTRI_3 subroutine dsytri_3 (uplo, n, a, lda, e, ipiv, work, lwork, info) DSYTRI_3 subroutine ssytri_3 (uplo, n, a, lda, e, ipiv, work, lwork, info) SSYTRI_3 subroutine zhetri_3 (uplo, n, a, lda, e, ipiv, work, lwork, info) ZHETRI_3 subroutine zsytri_3 (uplo, n, a, lda, e, ipiv, work, lwork, info) ZSYTRI_3</p> <h2>Function Documentation</h2> <h3>subroutine chetri_3 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRI_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CHETRI_3 computes the inverse of a complex Hermitian indefinite
!&gt; matrix A using the factorization computed by CHETRF_RK or CHETRF_BK:
!&gt;
!&gt;     A = P*U*D*(U**H)*(P**T) or A = P*L*D*(L**H)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; CHETRI_3 sets the leading dimension of the workspace  before calling
!&gt; CHETRI_3X that actually computes the inverse.  This is the blocked
!&gt; version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, diagonal of the block diagonal matrix D and
!&gt;          factors U or L as computed by CHETRF_RK and CHETRF_BK:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, if INFO = 0, the Hermitian inverse of the original
!&gt;          matrix.
!&gt;             If UPLO = 'U': the upper triangular part of the inverse
!&gt;             is formed and the part of A below the diagonal is not
!&gt;             referenced;
!&gt;             If UPLO = 'L': the lower triangular part of the inverse
!&gt;             is formed and the part of A above the diagonal is not
!&gt;             referenced.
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
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the optimal
!&gt;          size of the WORK array, returns this value as the first
!&gt;          entry of the WORK array, and no error message related to
!&gt;          LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine csytri_3 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CSYTRI_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CSYTRI_3 computes the inverse of a complex symmetric indefinite
!&gt; matrix A using the factorization computed by CSYTRF_RK or CSYTRF_BK:
!&gt;
!&gt;     A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; CSYTRI_3 sets the leading dimension of the workspace  before calling
!&gt; CSYTRI_3X that actually computes the inverse.  This is the blocked
!&gt; version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, diagonal of the block diagonal matrix D and
!&gt;          factors U or L as computed by CSYTRF_RK and CSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, if INFO = 0, the symmetric inverse of the original
!&gt;          matrix.
!&gt;             If UPLO = 'U': the upper triangular part of the inverse
!&gt;             is formed and the part of A below the diagonal is not
!&gt;             referenced;
!&gt;             If UPLO = 'L': the lower triangular part of the inverse
!&gt;             is formed and the part of A above the diagonal is not
!&gt;             referenced.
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
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N+NB+1)*(NB+3).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK. LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;
!&gt;          If LDWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the optimal
!&gt;          size of the WORK array, returns this value as the first
!&gt;          entry of the WORK array, and no error message related to
!&gt;          LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine dsytri_3 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRI_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; DSYTRI_3 computes the inverse of a real symmetric indefinite
!&gt; matrix A using the factorization computed by DSYTRF_RK or DSYTRF_BK:
!&gt;
!&gt;     A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; DSYTRI_3 sets the leading dimension of the workspace  before calling
!&gt; DSYTRI_3X that actually computes the inverse.  This is the blocked
!&gt; version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, diagonal of the block diagonal matrix D and
!&gt;          factors U or L as computed by DSYTRF_RK and DSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, if INFO = 0, the symmetric inverse of the original
!&gt;          matrix.
!&gt;             If UPLO = 'U': the upper triangular part of the inverse
!&gt;             is formed and the part of A below the diagonal is not
!&gt;             referenced;
!&gt;             If UPLO = 'L': the lower triangular part of the inverse
!&gt;             is formed and the part of A above the diagonal is not
!&gt;             referenced.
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
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the optimal
!&gt;          size of the WORK array, returns this value as the first
!&gt;          entry of the WORK array, and no error message related to
!&gt;          LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine ssytri_3 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRI_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; SSYTRI_3 computes the inverse of a real symmetric indefinite
!&gt; matrix A using the factorization computed by SSYTRF_RK or SSYTRF_BK:
!&gt;
!&gt;     A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; SSYTRI_3 sets the leading dimension of the workspace  before calling
!&gt; SSYTRI_3X that actually computes the inverse.  This is the blocked
!&gt; version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, diagonal of the block diagonal matrix D and
!&gt;          factors U or L as computed by SSYTRF_RK and SSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, if INFO = 0, the symmetric inverse of the original
!&gt;          matrix.
!&gt;             If UPLO = 'U': the upper triangular part of the inverse
!&gt;             is formed and the part of A below the diagonal is not
!&gt;             referenced;
!&gt;             If UPLO = 'L': the lower triangular part of the inverse
!&gt;             is formed and the part of A above the diagonal is not
!&gt;             referenced.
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
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.
!&gt;          If N = 0, LWORK &gt;= 1, else LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the optimal
!&gt;          size of the WORK array, returns this value as the first
!&gt;          entry of the WORK array, and no error message related to
!&gt;          LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine zhetri_3 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRI_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZHETRI_3 computes the inverse of a complex Hermitian indefinite
!&gt; matrix A using the factorization computed by ZHETRF_RK or ZHETRF_BK:
!&gt;
!&gt;     A = P*U*D*(U**H)*(P**T) or A = P*L*D*(L**H)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**H (or L**H) is the conjugate of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is Hermitian and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; ZHETRI_3 sets the leading dimension of the workspace  before calling
!&gt; ZHETRI_3X that actually computes the inverse.  This is the blocked
!&gt; version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, diagonal of the block diagonal matrix D and
!&gt;          factors U or L as computed by ZHETRF_RK and ZHETRF_BK:
!&gt;            a) ONLY diagonal elements of the Hermitian block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, if INFO = 0, the Hermitian inverse of the original
!&gt;          matrix.
!&gt;             If UPLO = 'U': the upper triangular part of the inverse
!&gt;             is formed and the part of A below the diagonal is not
!&gt;             referenced;
!&gt;             If UPLO = 'L': the lower triangular part of the inverse
!&gt;             is formed and the part of A above the diagonal is not
!&gt;             referenced.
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
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N+NB+1)*(NB+3).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK. LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;
!&gt;          If LDWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the optimal
!&gt;          size of the WORK array, returns this value as the first
!&gt;          entry of the WORK array, and no error message related to
!&gt;          LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine zsytri_3 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZSYTRI_3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZSYTRI_3 computes the inverse of a complex symmetric indefinite
!&gt; matrix A using the factorization computed by ZSYTRF_RK or ZSYTRF_BK:
!&gt;
!&gt;     A = P*U*D*(U**T)*(P**T) or A = P*L*D*(L**T)*(P**T),
!&gt;
!&gt; where U (or L) is unit upper (or lower) triangular matrix,
!&gt; U**T (or L**T) is the transpose of U (or L), P is a permutation
!&gt; matrix, P**T is the transpose of P, and D is symmetric and block
!&gt; diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; ZSYTRI_3 sets the leading dimension of the workspace  before calling
!&gt; ZSYTRI_3X that actually computes the inverse.  This is the blocked
!&gt; version of the algorithm, calling Level 3 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, diagonal of the block diagonal matrix D and
!&gt;          factors U or L as computed by ZSYTRF_RK and ZSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                should be provided on entry in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, if INFO = 0, the symmetric inverse of the original
!&gt;          matrix.
!&gt;             If UPLO = 'U': the upper triangular part of the inverse
!&gt;             is formed and the part of A below the diagonal is not
!&gt;             referenced;
!&gt;             If UPLO = 'L': the lower triangular part of the inverse
!&gt;             is formed and the part of A above the diagonal is not
!&gt;             referenced.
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
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N+NB+1)*(NB+3).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK. LWORK &gt;= (N+NB+1)*(NB+3).
!&gt;
!&gt;          If LDWORK = -1, then a workspace query is assumed;
!&gt;          the routine only calculates the optimal size of the optimal
!&gt;          size of the WORK array, returns this value as the first
!&gt;          entry of the WORK array, and no error message related to
!&gt;          LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) = 0; the matrix is singular and its
!&gt;               inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
