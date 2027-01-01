---
title: "hesv_rook(3)"
name: "hesv_rook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hesv_rook/"
description: "hesv_rook – {he,sy}sv_rook: rook (v2)"
---

<p>hesv_rook – {he,sy}sv_rook: rook (v2)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chesv_rook (uplo, n, nrhs, a, lda, ipiv, b, ldb, work, lwork, info) CHESV_ROOK computes the solution to a system of linear equations A * X = B for HE matrices using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod subroutine csysv_rook (uplo, n, nrhs, a, lda, ipiv, b, ldb, work, lwork, info) CSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices subroutine dsysv_rook (uplo, n, nrhs, a, lda, ipiv, b, ldb, work, lwork, info) DSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices subroutine ssysv_rook (uplo, n, nrhs, a, lda, ipiv, b, ldb, work, lwork, info) SSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices subroutine zhesv_rook (uplo, n, nrhs, a, lda, ipiv, b, ldb, work, lwork, info) ZHESV_ROOK computes the solution to a system of linear equations A * X = B for HE matrices using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod subroutine zsysv_rook (uplo, n, nrhs, a, lda, ipiv, b, ldb, work, lwork, info) ZSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices</p> <h2>Function Documentation</h2> <h3>subroutine chesv_rook (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHESV_ROOK</b> computes the solution to a system of linear equations A * X = B for HE matrices using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHESV_ROOK computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman () diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is Hermitian and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; CHETRF_ROOK is called to compute the factorization of a complex
!&gt; Hermition matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method.
!&gt;
!&gt; The factored form of A is then used to solve the system
!&gt; of equations A * X = B by calling CHETRS_ROOK (uses BLAS 2).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the block diagonal matrix D and the
!&gt;          multipliers used to obtain the factor U or L from the
!&gt;          factorization A = U*D*U**H or A = L*D*L**H as computed by
!&gt;          CHETRF_ROOK.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1, and for best performance
!&gt;          LWORK &gt;= max(1,N*NB), where NB is the optimal blocksize for
!&gt;          CHETRF_ROOK.
!&gt;          for LWORK &lt; N, TRS will be done with Level BLAS 2
!&gt;          for LWORK &gt;= N, TRS will be done with Level BLAS 3
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> 
<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; .fi</pre>
 <h3>subroutine csysv_rook (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> CSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYSV_ROOK computes the solution to a complex system of linear
!&gt; equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; CSYTRF_ROOK is called to compute the factorization of a complex
!&gt; symmetric matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method.
!&gt;
!&gt; The factored form of A is then used to solve the system
!&gt; of equations A * X = B by calling CSYTRS_ROOK.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the block diagonal matrix D and the
!&gt;          multipliers used to obtain the factor U or L from the
!&gt;          factorization A = U*D*U**T or A = L*D*L**T as computed by
!&gt;          CSYTRF_ROOK.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by CSYTRF_ROOK.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1, and for best performance
!&gt;          LWORK &gt;= max(1,N*NB), where NB is the optimal blocksize for
!&gt;          CSYTRF_ROOK.
!&gt;
!&gt;          TRS will be done with Level 2 BLAS
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   April 2012, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dsysv_rook (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYSV_ROOK computes the solution to a real system of linear
!&gt; equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; DSYTRF_ROOK is called to compute the factorization of a real
!&gt; symmetric matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method.
!&gt;
!&gt; The factored form of A is then used to solve the system
!&gt; of equations A * X = B by calling DSYTRS_ROOK.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the block diagonal matrix D and the
!&gt;          multipliers used to obtain the factor U or L from the
!&gt;          factorization A = U*D*U**T or A = L*D*L**T as computed by
!&gt;          DSYTRF_ROOK.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by DSYTRF_ROOK.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1, and for best performance
!&gt;          LWORK &gt;= max(1,N*NB), where NB is the optimal blocksize for
!&gt;          DSYTRF_ROOK.
!&gt;
!&gt;          TRS will be done with Level 2 BLAS
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   April 2012, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine ssysv_rook (character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYSV_ROOK computes the solution to a real system of linear
!&gt; equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; SSYTRF_ROOK is called to compute the factorization of a real
!&gt; symmetric matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method.
!&gt;
!&gt; The factored form of A is then used to solve the system
!&gt; of equations A * X = B by calling SSYTRS_ROOK.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the block diagonal matrix D and the
!&gt;          multipliers used to obtain the factor U or L from the
!&gt;          factorization A = U*D*U**T or A = L*D*L**T as computed by
!&gt;          SSYTRF_ROOK.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by SSYTRF_ROOK.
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

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1, and for best performance
!&gt;          LWORK &gt;= max(1,N*NB), where NB is the optimal blocksize for
!&gt;          SSYTRF_ROOK.
!&gt;
!&gt;          TRS will be done with Level 2 BLAS
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   April 2012, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zhesv_rook (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHESV_ROOK</b> computes the solution to a system of linear equations A * X = B for HE matrices using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHESV_ROOK computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; The bounded Bunch-Kaufman () diagonal pivoting method is used
!&gt; to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is Hermitian and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; ZHETRF_ROOK is called to compute the factorization of a complex
!&gt; Hermition matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method.
!&gt;
!&gt; The factored form of A is then used to solve the system
!&gt; of equations A * X = B by calling ZHETRS_ROOK (uses BLAS 2).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the block diagonal matrix D and the
!&gt;          multipliers used to obtain the factor U or L from the
!&gt;          factorization A = U*D*U**H or A = L*D*L**H as computed by
!&gt;          ZHETRF_ROOK.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1, and for best performance
!&gt;          LWORK &gt;= max(1,N*NB), where NB is the optimal blocksize for
!&gt;          ZHETRF_ROOK.
!&gt;          for LWORK &lt; N, TRS will be done with Level BLAS 2
!&gt;          for LWORK &gt;= N, TRS will be done with Level BLAS 3
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> 
<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; .fi</pre>
 <h3>subroutine zsysv_rook (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> ZSYSV_ROOK computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYSV_ROOK computes the solution to a complex system of linear
!&gt; equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; ZSYTRF_ROOK is called to compute the factorization of a complex
!&gt; symmetric matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method.
!&gt;
!&gt; The factored form of A is then used to solve the system
!&gt; of equations A * X = B by calling ZSYTRS_ROOK.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the block diagonal matrix D and the
!&gt;          multipliers used to obtain the factor U or L from the
!&gt;          factorization A = U*D*U**T or A = L*D*L**T as computed by
!&gt;          ZSYTRF_ROOK.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D,
!&gt;          as determined by ZSYTRF_ROOK.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= 1, and for best performance
!&gt;          LWORK &gt;= max(1,N*NB), where NB is the optimal blocksize for
!&gt;          ZSYTRF_ROOK.
!&gt;
!&gt;          TRS will be done with Level 2 BLAS
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;   December 2016, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
