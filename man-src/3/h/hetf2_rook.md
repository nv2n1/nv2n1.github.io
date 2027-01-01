---
title: "hetf2_rook(3)"
name: "hetf2_rook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetf2_rook/"
description: "hetf2_rook – {he,sy}tf2_rook: triangular factor, level 2"
---

<p>hetf2_rook – {he,sy}tf2_rook: triangular factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetf2_rook (uplo, n, a, lda, ipiv, info) CHETF2_ROOK computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(unblockedalgorithm). subroutine csytf2_rook (uplo, n, a, lda, ipiv, info) CSYTF2_ROOK computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(unblockedalgorithm). subroutine dsytf2_rook (uplo, n, a, lda, ipiv, info) DSYTF2_ROOK computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(unblockedalgorithm). subroutine ssytf2_rook (uplo, n, a, lda, ipiv, info) SSYTF2_ROOK computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(unblockedalgorithm). subroutine zhetf2_rook (uplo, n, a, lda, ipiv, info) ZHETF2_ROOK computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(unblockedalgorithm). subroutine zsytf2_rook (uplo, n, a, lda, ipiv, info) ZSYTF2_ROOK computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod(unblockedalgorithm).</p> <h2>Function Documentation</h2> <h3>subroutine chetf2_rook (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CHETF2_ROOK</b> computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETF2_ROOK computes the factorization of a complex Hermitian matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**H  or  A = L*D*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, U**H is the conjugate transpose of U, and D is
!&gt; Hermitian and block diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;             interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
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

<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt;  01-01-96 - Based on modifications by
!&gt;    J. Lewis, Boeing Computer Services Company
!&gt;    A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA
!&gt; </pre> <h3>subroutine csytf2_rook (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CSYTF2_ROOK</b> computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYTF2_ROOK computes the factorization of a complex symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, U**T is the transpose of U, and D is symmetric and
!&gt; block diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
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

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt;  01-01-96 - Based on modifications by
!&gt;    J. Lewis, Boeing Computer Services Company
!&gt;    A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville abd , USA
!&gt; </pre> <h3>subroutine dsytf2_rook (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DSYTF2_ROOK</b> computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTF2_ROOK computes the factorization of a real symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, U**T is the transpose of U, and D is symmetric and
!&gt; block diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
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

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt;  01-01-96 - Based on modifications by
!&gt;    J. Lewis, Boeing Computer Services Company
!&gt;    A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville abd , USA
!&gt; </pre> <h3>subroutine ssytf2_rook (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SSYTF2_ROOK</b> computes the factorization of a real symmetric indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTF2_ROOK computes the factorization of a real symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, U**T is the transpose of U, and D is symmetric and
!&gt; block diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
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

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt;  01-01-96 - Based on modifications by
!&gt;    J. Lewis, Boeing Computer Services Company
!&gt;    A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville abd , USA
!&gt; </pre> <h3>subroutine zhetf2_rook (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZHETF2_ROOK</b> computes the factorization of a complex Hermitian indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETF2_ROOK computes the factorization of a complex Hermitian matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**H  or  A = L*D*L**H
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, U**H is the conjugate transpose of U, and D is
!&gt; Hermitian and block diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;             interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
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

<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt;  01-01-96 - Based on modifications by
!&gt;    J. Lewis, Boeing Computer Services Company
!&gt;    A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA
!&gt; </pre> <h3>subroutine zsytf2_rook (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZSYTF2_ROOK</b> computes the factorization of a complex symmetric indefinite matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYTF2_ROOK computes the factorization of a complex symmetric matrix A
!&gt; using the bounded Bunch-Kaufman () diagonal pivoting method:
!&gt;
!&gt;    A = U*D*U**T  or  A = L*D*L**T
!&gt;
!&gt; where U (or L) is a product of permutation and unit upper (lower)
!&gt; triangular matrices, U**T is the transpose of U, and D is symmetric and
!&gt; block diagonal with 1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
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
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k-1 and -IPIV(k-1) were inerchaged,
!&gt;             D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If UPLO = 'L':
!&gt;             If IPIV(k) &gt; 0, then rows and columns k and IPIV(k)
!&gt;             were interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;
!&gt;             If IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0, then rows and
!&gt;             columns k and -IPIV(k) were interchanged and rows and
!&gt;             columns k+1 and -IPIV(k+1) were inerchaged,
!&gt;             D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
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

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt;  01-01-96 - Based on modifications by
!&gt;    J. Lewis, Boeing Computer Services Company
!&gt;    A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville abd , USA
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
