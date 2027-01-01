---
title: "pstf2(3)"
name: "pstf2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pstf2/"
description: "pstf2 – pstf2: triangular factor, with pivoting panel, level 2"
---

<p>pstf2 – pstf2: triangular factor, with pivoting panel, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpstf2 (uplo, n, a, lda, piv, rank, tol, work, info) CPSTF2 computes the Cholesky factorization with complete pivoting of complex Hermitian positive semidefinite matrix. subroutine dpstf2 (uplo, n, a, lda, piv, rank, tol, work, info) DPSTF2 computes the Cholesky factorization with complete pivoting of a real symmetric positive semidefinite matrix. subroutine spstf2 (uplo, n, a, lda, piv, rank, tol, work, info) SPSTF2 computes the Cholesky factorization with complete pivoting of a real symmetric positive semidefinite matrix. subroutine zpstf2 (uplo, n, a, lda, piv, rank, tol, work, info) ZPSTF2 computes the Cholesky factorization with complete pivoting of a complex Hermitian positive semidefinite matrix.</p> <h2>Function Documentation</h2> <h3>subroutine cpstf2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( n ) piv, integer rank, real tol, real, dimension( 2*n ) work, integer info)</h3>
<p><b>CPSTF2</b> computes the Cholesky factorization with complete pivoting of complex Hermitian positive semidefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPSTF2 computes the Cholesky factorization with complete
!&gt; pivoting of a complex Hermitian positive semidefinite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    P**T * A * P = U**H * U ,  if UPLO = 'U',
!&gt;    P**T * A * P = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular, and
!&gt; P is stored as vector PIV.
!&gt;
!&gt; This algorithm does not attempt to check that A is positive
!&gt; semidefinite. This version of the algorithm calls level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization as above.
!&gt; </pre>
<p><i>PIV</i></p>

<pre>!&gt;          PIV is INTEGER array, dimension (N)
!&gt;          PIV is such that the nonzero entries are P( PIV(K), K ) = 1.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The rank of A given by the number of steps the algorithm
!&gt;          completed.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is REAL
!&gt;          User defined tolerance. If TOL &lt; 0, then N*U*MAX( A( K,K ) )
!&gt;          will be used. The algorithm terminates at the (K-1)st step
!&gt;          if the pivot &lt;= TOL.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt;          Work space.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt; 0: If INFO = -K, the K-th argument had an illegal value,
!&gt;          = 0: algorithm completed successfully, and
!&gt;          &gt; 0: the matrix A is either rank deficient with computed rank
!&gt;               as returned in RANK, or is not positive semidefinite. See
!&gt;               Section 7 of LAPACK Working Note #161 for further
!&gt;               information.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpstf2 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( n ) piv, integer rank, double precision tol, double precision, dimension( 2*n ) work, integer info)</h3>
<p><b>DPSTF2</b> computes the Cholesky factorization with complete pivoting of a real symmetric positive semidefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPSTF2 computes the Cholesky factorization with complete
!&gt; pivoting of a real symmetric positive semidefinite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    P**T * A * P = U**T * U ,  if UPLO = 'U',
!&gt;    P**T * A * P = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular, and
!&gt; P is stored as vector PIV.
!&gt;
!&gt; This algorithm does not attempt to check that A is positive
!&gt; semidefinite. This version of the algorithm calls level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization as above.
!&gt; </pre>
<p><i>PIV</i></p>

<pre>!&gt;          PIV is INTEGER array, dimension (N)
!&gt;          PIV is such that the nonzero entries are P( PIV(K), K ) = 1.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The rank of A given by the number of steps the algorithm
!&gt;          completed.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is DOUBLE PRECISION
!&gt;          User defined tolerance. If TOL &lt; 0, then N*U*MAX( A( K,K ) )
!&gt;          will be used. The algorithm terminates at the (K-1)st step
!&gt;          if the pivot &lt;= TOL.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt;          Work space.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt; 0: If INFO = -K, the K-th argument had an illegal value,
!&gt;          = 0: algorithm completed successfully, and
!&gt;          &gt; 0: the matrix A is either rank deficient with computed rank
!&gt;               as returned in RANK, or is not positive semidefinite. See
!&gt;               Section 7 of LAPACK Working Note #161 for further
!&gt;               information.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spstf2 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( n ) piv, integer rank, real tol, real, dimension( 2*n ) work, integer info)</h3>
<p><b>SPSTF2</b> computes the Cholesky factorization with complete pivoting of a real symmetric positive semidefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPSTF2 computes the Cholesky factorization with complete
!&gt; pivoting of a real symmetric positive semidefinite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    P**T * A * P = U**T * U ,  if UPLO = 'U',
!&gt;    P**T * A * P = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular, and
!&gt; P is stored as vector PIV.
!&gt;
!&gt; This algorithm does not attempt to check that A is positive
!&gt; semidefinite. This version of the algorithm calls level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization as above.
!&gt; </pre>
<p><i>PIV</i></p>

<pre>!&gt;          PIV is INTEGER array, dimension (N)
!&gt;          PIV is such that the nonzero entries are P( PIV(K), K ) = 1.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The rank of A given by the number of steps the algorithm
!&gt;          completed.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is REAL
!&gt;          User defined tolerance. If TOL &lt; 0, then N*U*MAX( A( K,K ) )
!&gt;          will be used. The algorithm terminates at the (K-1)st step
!&gt;          if the pivot &lt;= TOL.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt;          Work space.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt; 0: If INFO = -K, the K-th argument had an illegal value,
!&gt;          = 0: algorithm completed successfully, and
!&gt;          &gt; 0: the matrix A is either rank deficient with computed rank
!&gt;               as returned in RANK, or is not positive semidefinite. See
!&gt;               Section 7 of LAPACK Working Note #161 for further
!&gt;               information.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpstf2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( n ) piv, integer rank, double precision tol, double precision, dimension( 2*n ) work, integer info)</h3>
<p><b>ZPSTF2</b> computes the Cholesky factorization with complete pivoting of a complex Hermitian positive semidefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPSTF2 computes the Cholesky factorization with complete
!&gt; pivoting of a complex Hermitian positive semidefinite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    P**T * A * P = U**H * U ,  if UPLO = 'U',
!&gt;    P**T * A * P = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular, and
!&gt; P is stored as vector PIV.
!&gt;
!&gt; This algorithm does not attempt to check that A is positive
!&gt; semidefinite. This version of the algorithm calls level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization as above.
!&gt; </pre>
<p><i>PIV</i></p>

<pre>!&gt;          PIV is INTEGER array, dimension (N)
!&gt;          PIV is such that the nonzero entries are P( PIV(K), K ) = 1.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The rank of A given by the number of steps the algorithm
!&gt;          completed.
!&gt; </pre>
<p><i>TOL</i></p>

<pre>!&gt;          TOL is DOUBLE PRECISION
!&gt;          User defined tolerance. If TOL &lt; 0, then N*U*MAX( A( K,K ) )
!&gt;          will be used. The algorithm terminates at the (K-1)st step
!&gt;          if the pivot &lt;= TOL.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt;          Work space.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          &lt; 0: If INFO = -K, the K-th argument had an illegal value,
!&gt;          = 0: algorithm completed successfully, and
!&gt;          &gt; 0: the matrix A is either rank deficient with computed rank
!&gt;               as returned in RANK, or is not positive semidefinite. See
!&gt;               Section 7 of LAPACK Working Note #161 for further
!&gt;               information.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
