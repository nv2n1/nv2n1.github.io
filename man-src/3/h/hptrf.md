---
title: "hptrf(3)"
name: "hptrf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hptrf/"
description: "hptrf – {hp,sp}trf: triangular factor"
---

<p>hptrf – {hp,sp}trf: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chptrf (uplo, n, ap, ipiv, info) CHPTRF subroutine csptrf (uplo, n, ap, ipiv, info) CSPTRF subroutine dsptrf (uplo, n, ap, ipiv, info) DSPTRF subroutine ssptrf (uplo, n, ap, ipiv, info) SSPTRF subroutine zhptrf (uplo, n, ap, ipiv, info) ZHPTRF subroutine zsptrf (uplo, n, ap, ipiv, info) ZSPTRF</p> <h2>Function Documentation</h2> <h3>subroutine chptrf (character uplo, integer n, complex, dimension( * ) ap, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CHPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPTRF computes the factorization of a complex Hermitian packed
!&gt; matrix A using the Bunch-Kaufman diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**H  or  A = L*D*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is Hermitian and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L, stored as a packed triangular
!&gt;          matrix overwriting A (see below for further details).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if it
!&gt;               is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**H, where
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
!&gt;  If UPLO = 'L', then A = L*D*L**H, where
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
<p>J. Lewis, Boeing Computer Services Company</p> <h3>subroutine csptrf (character uplo, integer n, complex, dimension( * ) ap, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CSPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPTRF computes the factorization of a complex symmetric matrix A
!&gt; stored in packed format using the Bunch-Kaufman diagonal pivoting
!&gt; method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L, stored as a packed triangular
!&gt;          matrix overwriting A (see below for further details).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if it
!&gt;               is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  5-96 - Based on modifications by J. Lewis, Boeing Computer Services
!&gt;         Company
!&gt;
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
!&gt; </pre> <h3>subroutine dsptrf (character uplo, integer n, double precision, dimension( * ) ap, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DSPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPTRF computes the factorization of a real symmetric matrix A stored
!&gt; in packed format using the Bunch-Kaufman diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L, stored as a packed triangular
!&gt;          matrix overwriting A (see below for further details).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if it
!&gt;               is used to solve a system of equations.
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
<p>J. Lewis, Boeing Computer Services Company</p> <h3>subroutine ssptrf (character uplo, integer n, real, dimension( * ) ap, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SSPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPTRF computes the factorization of a real symmetric matrix A stored
!&gt; in packed format using the Bunch-Kaufman diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L, stored as a packed triangular
!&gt;          matrix overwriting A (see below for further details).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if it
!&gt;               is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  5-96 - Based on modifications by J. Lewis, Boeing Computer Services
!&gt;         Company
!&gt;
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
!&gt; </pre> <h3>subroutine zhptrf (character uplo, integer n, complex*16, dimension( * ) ap, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZHPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPTRF computes the factorization of a complex Hermitian packed
!&gt; matrix A using the Bunch-Kaufman diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**H  or  A = L*D*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is Hermitian and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L, stored as a packed triangular
!&gt;          matrix overwriting A (see below for further details).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if it
!&gt;               is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  If UPLO = 'U', then A = U*D*U**H, where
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
!&gt;  If UPLO = 'L', then A = L*D*L**H, where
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
<p>J. Lewis, Boeing Computer Services Company</p> <h3>subroutine zsptrf (character uplo, integer n, complex*16, dimension( * ) ap, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZSPTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPTRF computes the factorization of a complex symmetric matrix A
!&gt; stored in packed format using the Bunch-Kaufman diagonal pivoting
!&gt; method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, and D is symmetric and block diagonal with
!&gt; 1-by-1 and 2-by-2 diagonal blocks.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L, stored as a packed triangular
!&gt;          matrix overwriting A (see below for further details).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, D(i,i) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular, and division by zero will occur if it
!&gt;               is used to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  5-96 - Based on modifications by J. Lewis, Boeing Computer Services
!&gt;         Company
!&gt;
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
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
