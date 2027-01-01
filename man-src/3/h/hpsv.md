---
title: "hpsv(3)"
name: "hpsv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpsv/"
description: "hpsv – {hp,sp}sv: factor and solve"
---

<p>hpsv – {hp,sp}sv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpsv (uplo, n, nrhs, ap, ipiv, b, ldb, info) CHPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine cspsv (uplo, n, nrhs, ap, ipiv, b, ldb, info) CSPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine dspsv (uplo, n, nrhs, ap, ipiv, b, ldb, info) DSPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine sspsv (uplo, n, nrhs, ap, ipiv, b, ldb, info) SSPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zhpsv (uplo, n, nrhs, ap, ipiv, b, ldb, info) ZHPSV computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zspsv (uplo, n, nrhs, ap, ipiv, b, ldb, info) ZSPSV computes the solution to system of linear equations A * X = B for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine chpsv (character uplo, integer n, integer nrhs, complex, dimension( * ) ap, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CHPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian matrix stored in packed format and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**H,  if UPLO = 'U', or
!&gt;    A = L * D * L**H,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, D is Hermitian and block diagonal with 1-by-1
!&gt; and 2-by-2 diagonal blocks.  The factored form of A is then used to
!&gt; solve the system of equations A * X = B.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by CHPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D, as
!&gt;          determined by CHPTRF.  If IPIV(k) &gt; 0, then rows and columns
!&gt;          k and IPIV(k) were interchanged, and D(k,k) is a 1-by-1
!&gt;          diagonal block.  If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0,
!&gt;          then rows and columns k-1 and -IPIV(k) were interchanged and
!&gt;          D(k-1:k,k-1:k) is a 2-by-2 diagonal block.  If UPLO = 'L' and
!&gt;          IPIV(k) = IPIV(k+1) &lt; 0, then rows and columns k+1 and
!&gt;          -IPIV(k) were interchanged and D(k:k+1,k:k+1) is a 2-by-2
!&gt;          diagonal block.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, so the solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the Hermitian matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine cspsv (character uplo, integer n, integer nrhs, complex, dimension( * ) ap, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CSPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix stored in packed format and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, D is symmetric and block diagonal with 1-by-1
!&gt; and 2-by-2 diagonal blocks.  The factored form of A is then used to
!&gt; solve the system of equations A * X = B.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by CSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D, as
!&gt;          determined by CSPTRF.  If IPIV(k) &gt; 0, then rows and columns
!&gt;          k and IPIV(k) were interchanged, and D(k,k) is a 1-by-1
!&gt;          diagonal block.  If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0,
!&gt;          then rows and columns k-1 and -IPIV(k) were interchanged and
!&gt;          D(k-1:k,k-1:k) is a 2-by-2 diagonal block.  If UPLO = 'L' and
!&gt;          IPIV(k) = IPIV(k+1) &lt; 0, then rows and columns k+1 and
!&gt;          -IPIV(k) were interchanged and D(k:k+1,k:k+1) is a 2-by-2
!&gt;          diagonal block.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, so the solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine dspsv (character uplo, integer n, integer nrhs, double precision, dimension( * ) ap, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DSPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix stored in packed format and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, D is symmetric and block diagonal with 1-by-1
!&gt; and 2-by-2 diagonal blocks.  The factored form of A is then used to
!&gt; solve the system of equations A * X = B.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by DSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D, as
!&gt;          determined by DSPTRF.  If IPIV(k) &gt; 0, then rows and columns
!&gt;          k and IPIV(k) were interchanged, and D(k,k) is a 1-by-1
!&gt;          diagonal block.  If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0,
!&gt;          then rows and columns k-1 and -IPIV(k) were interchanged and
!&gt;          D(k-1:k,k-1:k) is a 2-by-2 diagonal block.  If UPLO = 'L' and
!&gt;          IPIV(k) = IPIV(k+1) &lt; 0, then rows and columns k+1 and
!&gt;          -IPIV(k) were interchanged and D(k:k+1,k:k+1) is a 2-by-2
!&gt;          diagonal block.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, so the solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine sspsv (character uplo, integer n, integer nrhs, real, dimension( * ) ap, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SSPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix stored in packed format and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, D is symmetric and block diagonal with 1-by-1
!&gt; and 2-by-2 diagonal blocks.  The factored form of A is then used to
!&gt; solve the system of equations A * X = B.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by SSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D, as
!&gt;          determined by SSPTRF.  If IPIV(k) &gt; 0, then rows and columns
!&gt;          k and IPIV(k) were interchanged, and D(k,k) is a 1-by-1
!&gt;          diagonal block.  If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0,
!&gt;          then rows and columns k-1 and -IPIV(k) were interchanged and
!&gt;          D(k-1:k,k-1:k) is a 2-by-2 diagonal block.  If UPLO = 'L' and
!&gt;          IPIV(k) = IPIV(k+1) &lt; 0, then rows and columns k+1 and
!&gt;          -IPIV(k) were interchanged and D(k:k+1,k:k+1) is a 2-by-2
!&gt;          diagonal block.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, so the solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine zhpsv (character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZHPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian matrix stored in packed format and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**H,  if UPLO = 'U', or
!&gt;    A = L * D * L**H,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, D is Hermitian and block diagonal with 1-by-1
!&gt; and 2-by-2 diagonal blocks.  The factored form of A is then used to
!&gt; solve the system of equations A * X = B.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by ZHPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D, as
!&gt;          determined by ZHPTRF.  If IPIV(k) &gt; 0, then rows and columns
!&gt;          k and IPIV(k) were interchanged, and D(k,k) is a 1-by-1
!&gt;          diagonal block.  If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0,
!&gt;          then rows and columns k-1 and -IPIV(k) were interchanged and
!&gt;          D(k-1:k,k-1:k) is a 2-by-2 diagonal block.  If UPLO = 'L' and
!&gt;          IPIV(k) = IPIV(k+1) &lt; 0, then rows and columns k+1 and
!&gt;          -IPIV(k) were interchanged and D(k:k+1,k:k+1) is a 2-by-2
!&gt;          diagonal block.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, so the solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the Hermitian matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine zspsv (character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZSPSV computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric matrix stored in packed format and X
!&gt; and B are N-by-NRHS matrices.
!&gt;
!&gt; The diagonal pivoting method is used to factor A as
!&gt;    A = U * D * U**T,  if UPLO = 'U', or
!&gt;    A = L * D * L**T,  if UPLO = 'L',
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, D is symmetric and block diagonal with 1-by-1
!&gt; and 2-by-2 diagonal blocks.  The factored form of A is then used to
!&gt; solve the system of equations A * X = B.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by ZSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D, as
!&gt;          determined by ZSPTRF.  If IPIV(k) &gt; 0, then rows and columns
!&gt;          k and IPIV(k) were interchanged, and D(k,k) is a 1-by-1
!&gt;          diagonal block.  If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0,
!&gt;          then rows and columns k-1 and -IPIV(k) were interchanged and
!&gt;          D(k-1:k,k-1:k) is a 2-by-2 diagonal block.  If UPLO = 'L' and
!&gt;          IPIV(k) = IPIV(k+1) &lt; 0, then rows and columns k+1 and
!&gt;          -IPIV(k) were interchanged and D(k:k+1,k:k+1) is a 2-by-2
!&gt;          diagonal block.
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the block diagonal matrix D is
!&gt;                exactly singular, so the solution could not be
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
