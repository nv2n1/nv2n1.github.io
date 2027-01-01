---
title: "hptri(3)"
name: "hptri"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hptri/"
description: "hptri – {hp,sp}tri: triangular inverse"
---

<p>hptri – {hp,sp}tri: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chptri (uplo, n, ap, ipiv, work, info) CHPTRI subroutine csptri (uplo, n, ap, ipiv, work, info) CSPTRI subroutine dsptri (uplo, n, ap, ipiv, work, info) DSPTRI subroutine ssptri (uplo, n, ap, ipiv, work, info) SSPTRI subroutine zhptri (uplo, n, ap, ipiv, work, info) ZHPTRI subroutine zsptri (uplo, n, ap, ipiv, work, info) ZSPTRI</p> <h2>Function Documentation</h2> <h3>subroutine chptri (character uplo, integer n, complex, dimension( * ) ap, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer info)</h3>
<p><b>CHPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPTRI computes the inverse of a complex Hermitian indefinite matrix
!&gt; A in packed storage using the factorization A = U*D*U**H or
!&gt; A = L*D*L**H computed by CHPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**H;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CHPTRF,
!&gt;          stored as a packed triangular matrix.
!&gt;
!&gt;          On exit, if INFO = 0, the (Hermitian) inverse of the original
!&gt;          matrix, stored as a packed triangular matrix. The j-th column
!&gt;          of inv(A) is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = inv(A)(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L',
!&gt;             AP(i + (j-1)*(2n-j)/2) = inv(A)(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CHPTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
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

<p>NAG Ltd.</p> <h3>subroutine csptri (character uplo, integer n, complex, dimension( * ) ap, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer info)</h3>
<p><b>CSPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPTRI computes the inverse of a complex symmetric indefinite matrix
!&gt; A in packed storage using the factorization A = U*D*U**T or
!&gt; A = L*D*L**T computed by CSPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by CSPTRF,
!&gt;          stored as a packed triangular matrix.
!&gt;
!&gt;          On exit, if INFO = 0, the (symmetric) inverse of the original
!&gt;          matrix, stored as a packed triangular matrix. The j-th column
!&gt;          of inv(A) is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = inv(A)(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L',
!&gt;             AP(i + (j-1)*(2n-j)/2) = inv(A)(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSPTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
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

<p>NAG Ltd.</p> <h3>subroutine dsptri (character uplo, integer n, double precision, dimension( * ) ap, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPTRI computes the inverse of a real symmetric indefinite matrix
!&gt; A in packed storage using the factorization A = U*D*U**T or
!&gt; A = L*D*L**T computed by DSPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by DSPTRF,
!&gt;          stored as a packed triangular matrix.
!&gt;
!&gt;          On exit, if INFO = 0, the (symmetric) inverse of the original
!&gt;          matrix, stored as a packed triangular matrix. The j-th column
!&gt;          of inv(A) is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = inv(A)(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L',
!&gt;             AP(i + (j-1)*(2n-j)/2) = inv(A)(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSPTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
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

<p>NAG Ltd.</p> <h3>subroutine ssptri (character uplo, integer n, real, dimension( * ) ap, integer, dimension( * ) ipiv, real, dimension( * ) work, integer info)</h3>
<p><b>SSPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPTRI computes the inverse of a real symmetric indefinite matrix
!&gt; A in packed storage using the factorization A = U*D*U**T or
!&gt; A = L*D*L**T computed by SSPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by SSPTRF,
!&gt;          stored as a packed triangular matrix.
!&gt;
!&gt;          On exit, if INFO = 0, the (symmetric) inverse of the original
!&gt;          matrix, stored as a packed triangular matrix. The j-th column
!&gt;          of inv(A) is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = inv(A)(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L',
!&gt;             AP(i + (j-1)*(2n-j)/2) = inv(A)(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSPTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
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

<p>NAG Ltd.</p> <h3>subroutine zhptri (character uplo, integer n, complex*16, dimension( * ) ap, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZHPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPTRI computes the inverse of a complex Hermitian indefinite matrix
!&gt; A in packed storage using the factorization A = U*D*U**H or
!&gt; A = L*D*L**H computed by ZHPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**H;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by ZHPTRF,
!&gt;          stored as a packed triangular matrix.
!&gt;
!&gt;          On exit, if INFO = 0, the (Hermitian) inverse of the original
!&gt;          matrix, stored as a packed triangular matrix. The j-th column
!&gt;          of inv(A) is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = inv(A)(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L',
!&gt;             AP(i + (j-1)*(2n-j)/2) = inv(A)(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZHPTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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

<p>NAG Ltd.</p> <h3>subroutine zsptri (character uplo, integer n, complex*16, dimension( * ) ap, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZSPTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPTRI computes the inverse of a complex symmetric indefinite matrix
!&gt; A in packed storage using the factorization A = U*D*U**T or
!&gt; A = L*D*L**T computed by ZSPTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the block diagonal matrix D and the multipliers
!&gt;          used to obtain the factor U or L as computed by ZSPTRF,
!&gt;          stored as a packed triangular matrix.
!&gt;
!&gt;          On exit, if INFO = 0, the (symmetric) inverse of the original
!&gt;          matrix, stored as a packed triangular matrix. The j-th column
!&gt;          of inv(A) is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = inv(A)(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L',
!&gt;             AP(i + (j-1)*(2n-j)/2) = inv(A)(i,j) for j&lt;=i&lt;=n.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSPTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
