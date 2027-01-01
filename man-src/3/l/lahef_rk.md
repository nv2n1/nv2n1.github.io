---
title: "lahef_rk(3)"
name: "lahef_rk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lahef_rk/"
description: "lahef_rk – la{he,sy}f_rk: triangular factor step"
---

<p>lahef_rk – la{he,sy}f_rk: triangular factor step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clahef_rk (uplo, n, nb, kb, a, lda, e, ipiv, w, ldw, info) CLAHEF_RK computes a partial factorization of a complex Hermitian indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method. subroutine clasyf_rk (uplo, n, nb, kb, a, lda, e, ipiv, w, ldw, info) CLASYF_RK computes a partial factorization of a complex symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method. subroutine dlasyf_rk (uplo, n, nb, kb, a, lda, e, ipiv, w, ldw, info) DLASYF_RK computes a partial factorization of a real symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method. subroutine slasyf_rk (uplo, n, nb, kb, a, lda, e, ipiv, w, ldw, info) SLASYF_RK computes a partial factorization of a real symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method. subroutine zlahef_rk (uplo, n, nb, kb, a, lda, e, ipiv, w, ldw, info) ZLAHEF_RK computes a partial factorization of a complex Hermitian indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method. subroutine zlasyf_rk (uplo, n, nb, kb, a, lda, e, ipiv, w, ldw, info) ZLASYF_RK computes a partial factorization of a complex symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p> <h2>Function Documentation</h2> <h3>subroutine clahef_rk (character uplo, integer n, integer nb, integer kb, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>CLAHEF_RK</b> computes a partial factorization of a complex Hermitian indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CLAHEF_RK computes a partial factorization of a complex Hermitian
!&gt; matrix A using the bounded Bunch-Kaufman (rook) diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**H U22**H )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**H L21**H )  if UPLO = 'L',
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; CLAHEF_RK is an auxiliary routine called by CHETRF_RK. It uses
!&gt; blocked code (calling Level 3 BLAS) to update the submatrix
!&gt; A11 (if UPLO = 'U') or A22 (if UPLO = 'L').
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
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The maximum number of columns of the matrix A that should be
!&gt;          factored.  NB should be at least 2 to allow for 2-by-2 pivot
!&gt;          blocks.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns of A that were actually factored.
!&gt;          KB is either NB-1 or NB, or N if N &lt;= NB.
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
!&gt;          at each factorization step.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,N-KB+1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,1:KB).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (LDW,NB)
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W.  LDW &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine clasyf_rk (character uplo, integer n, integer nb, integer kb, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, complex, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>CLASYF_RK</b> computes a partial factorization of a complex symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; CLASYF_RK computes a partial factorization of a complex symmetric
!&gt; matrix A using the bounded Bunch-Kaufman (rook) diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L',
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; CLASYF_RK is an auxiliary routine called by CSYTRF_RK. It uses
!&gt; blocked code (calling Level 3 BLAS) to update the submatrix
!&gt; A11 (if UPLO = 'U') or A22 (if UPLO = 'L').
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
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The maximum number of columns of the matrix A that should be
!&gt;          factored.  NB should be at least 2 to allow for 2-by-2 pivot
!&gt;          blocks.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns of A that were actually factored.
!&gt;          KB is either NB-1 or NB, or N if N &lt;= NB.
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
!&gt;          at each factorization step.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,N-KB+1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,1:KB).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (LDW,NB)
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W.  LDW &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine dlasyf_rk (character uplo, integer n, integer nb, integer kb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, double precision, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>DLASYF_RK</b> computes a partial factorization of a real symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; DLASYF_RK computes a partial factorization of a real symmetric
!&gt; matrix A using the bounded Bunch-Kaufman (rook) diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L',
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; DLASYF_RK is an auxiliary routine called by DSYTRF_RK. It uses
!&gt; blocked code (calling Level 3 BLAS) to update the submatrix
!&gt; A11 (if UPLO = 'U') or A22 (if UPLO = 'L').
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
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The maximum number of columns of the matrix A that should be
!&gt;          factored.  NB should be at least 2 to allow for 2-by-2 pivot
!&gt;          blocks.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns of A that were actually factored.
!&gt;          KB is either NB-1 or NB, or N if N &lt;= NB.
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
!&gt;          at each factorization step.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,N-KB+1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,1:KB).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (LDW,NB)
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W.  LDW &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine slasyf_rk (character uplo, integer n, integer nb, integer kb, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, real, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>SLASYF_RK</b> computes a partial factorization of a real symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; SLASYF_RK computes a partial factorization of a real symmetric
!&gt; matrix A using the bounded Bunch-Kaufman (rook) diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L',
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; SLASYF_RK is an auxiliary routine called by SSYTRF_RK. It uses
!&gt; blocked code (calling Level 3 BLAS) to update the submatrix
!&gt; A11 (if UPLO = 'U') or A22 (if UPLO = 'L').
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
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The maximum number of columns of the matrix A that should be
!&gt;          factored.  NB should be at least 2 to allow for 2-by-2 pivot
!&gt;          blocks.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns of A that were actually factored.
!&gt;          KB is either NB-1 or NB, or N if N &lt;= NB.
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
!&gt;          at each factorization step.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,N-KB+1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,1:KB).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (LDW,NB)
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W.  LDW &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine zlahef_rk (character uplo, integer n, integer nb, integer kb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>ZLAHEF_RK</b> computes a partial factorization of a complex Hermitian indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZLAHEF_RK computes a partial factorization of a complex Hermitian
!&gt; matrix A using the bounded Bunch-Kaufman (rook) diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**H U22**H )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**H L21**H )  if UPLO = 'L',
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; ZLAHEF_RK is an auxiliary routine called by ZHETRF_RK. It uses
!&gt; blocked code (calling Level 3 BLAS) to update the submatrix
!&gt; A11 (if UPLO = 'U') or A22 (if UPLO = 'L').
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
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The maximum number of columns of the matrix A that should be
!&gt;          factored.  NB should be at least 2 to allow for 2-by-2 pivot
!&gt;          blocks.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns of A that were actually factored.
!&gt;          KB is either NB-1 or NB, or N if N &lt;= NB.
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
!&gt;          at each factorization step.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,N-KB+1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,1:KB).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (LDW,NB)
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W.  LDW &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine zlasyf_rk (character uplo, integer n, integer nb, integer kb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, complex*16, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>ZLASYF_RK</b> computes a partial factorization of a complex symmetric indefinite matrix using bounded Bunch-Kaufman (rook) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt; ZLASYF_RK computes a partial factorization of a complex symmetric
!&gt; matrix A using the bounded Bunch-Kaufman (rook) diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L',
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; ZLASYF_RK is an auxiliary routine called by ZSYTRF_RK. It uses
!&gt; blocked code (calling Level 3 BLAS) to update the submatrix
!&gt; A11 (if UPLO = 'U') or A22 (if UPLO = 'L').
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
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The maximum number of columns of the matrix A that should be
!&gt;          factored.  NB should be at least 2 to allow for 2-by-2 pivot
!&gt;          blocks.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns of A that were actually factored.
!&gt;          KB is either NB-1 or NB, or N if N &lt;= NB.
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
!&gt;          at each factorization step.
!&gt;
!&gt;          If UPLO = 'U',
!&gt;          ( in factorization order, k decreases from N to 1 ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,N-KB+1:N);
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k-1) &lt; 0 means:
!&gt;               D(k-1:k,k-1:k) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the matrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k-1) != k-1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,N-KB+1:N).
!&gt;                  If -IPIV(k-1) = k-1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &lt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt;
!&gt;          If UPLO = 'L',
!&gt;          ( in factorization order, k increases from 1 to N ):
!&gt;            a) A single positive entry IPIV(k) &gt; 0 means:
!&gt;               D(k,k) is a 1-by-1 diagonal block.
!&gt;               If IPIV(k) != k, rows and columns k and IPIV(k) were
!&gt;               interchanged in the submatrix A(1:N,1:KB).
!&gt;               If IPIV(k) = k, no interchange occurred.
!&gt;
!&gt;            b) A pair of consecutive negative entries
!&gt;               IPIV(k) &lt; 0 and IPIV(k+1) &lt; 0 means:
!&gt;               D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;               (NOTE: negative entries in IPIV appear ONLY in pairs).
!&gt;               1) If -IPIV(k) != k, rows and columns
!&gt;                  k and -IPIV(k) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k) = k, no interchange occurred.
!&gt;               2) If -IPIV(k+1) != k+1, rows and columns
!&gt;                  k-1 and -IPIV(k-1) were interchanged
!&gt;                  in the submatrix A(1:N,1:KB).
!&gt;                  If -IPIV(k+1) = k+1, no interchange occurred.
!&gt;
!&gt;            c) In both cases a) and b) is always ABS( IPIV(k) ) &gt;= k.
!&gt;
!&gt;            d) NOTE: Any entry IPIV(k) is always NONZERO on output.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (LDW,NB)
!&gt; </pre>
<p><i>LDW</i></p>

<pre>!&gt;          LDW is INTEGER
!&gt;          The leading dimension of the array W.  LDW &gt;= max(1,N).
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
