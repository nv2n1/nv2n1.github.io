---
title: "lahef_rook(3)"
name: "lahef_rook"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lahef_rook/"
description: "lahef_rook – la{he,sy}f_rook: triangular factor step"
---

<p>lahef_rook – la{he,sy}f_rook: triangular factor step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clahef_rook (uplo, n, nb, kb, a, lda, ipiv, w, ldw, info) subroutine clasyf_rook (uplo, n, nb, kb, a, lda, ipiv, w, ldw, info) CLASYF_ROOK computes a partial factorization of a complex symmetric matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod. subroutine dlasyf_rook (uplo, n, nb, kb, a, lda, ipiv, w, ldw, info) DLASYF_ROOK *&gt; DLASYF_ROOK computes a partial factorization of a real symmetric matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod. subroutine slasyf_rook (uplo, n, nb, kb, a, lda, ipiv, w, ldw, info) SLASYF_ROOK computes a partial factorization of a real symmetric matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod. subroutine zlahef_rook (uplo, n, nb, kb, a, lda, ipiv, w, ldw, info) subroutine zlasyf_rook (uplo, n, nb, kb, a, lda, ipiv, w, ldw, info) ZLASYF_ROOK computes a partial factorization of a complex symmetric matrix using the bounded Bunch-Kaufman (rook")diagonalpivotingmethod.</p> <h2>Function Documentation</h2> <h3>subroutine clahef_rook (character uplo, integer n, integer nb, integer kb, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAHEF_ROOK computes a partial factorization of a complex Hermitian
!&gt; matrix A using the bounded Bunch-Kaufman () diagonal pivoting
!&gt; method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I      0     )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**H U22**H )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**H L21**H )  if UPLO = 'L'
!&gt;       ( L21  I ) (  0  A22 ) (  0      I     )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt; Note that U**H denotes the conjugate transpose of U.
!&gt;
!&gt; CLAHEF_ROOK is an auxiliary routine called by CHETRF_ROOK. It uses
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, A contains details of the partial factorization.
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
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013, Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt; </pre> <h3>subroutine clasyf_rook (character uplo, integer n, integer nb, integer kb, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>CLASYF_ROOK</b> computes a partial factorization of a complex symmetric matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASYF_ROOK computes a partial factorization of a complex symmetric
!&gt; matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L'
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; CLASYF_ROOK is an auxiliary routine called by CSYTRF_ROOK. It uses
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, A contains details of the partial factorization.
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
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine dlasyf_rook (character uplo, integer n, integer nb, integer kb, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>DLASYF_ROOK</b> *&gt; DLASYF_ROOK computes a partial factorization of a real symmetric matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASYF_ROOK computes a partial factorization of a real symmetric
!&gt; matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L'
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; DLASYF_ROOK is an auxiliary routine called by DSYTRF_ROOK. It uses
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, A contains details of the partial factorization.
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
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine slasyf_rook (character uplo, integer n, integer nb, integer kb, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>SLASYF_ROOK</b> computes a partial factorization of a real symmetric matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASYF_ROOK computes a partial factorization of a real symmetric
!&gt; matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L'
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; SLASYF_ROOK is an auxiliary routine called by SSYTRF_ROOK. It uses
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, A contains details of the partial factorization.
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
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,     Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h3>subroutine zlahef_rook (character uplo, integer n, integer nb, integer kb, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAHEF_ROOK computes a partial factorization of a complex Hermitian
!&gt; matrix A using the bounded Bunch-Kaufman () diagonal pivoting
!&gt; method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I      0     )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**H U22**H )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**H L21**H )  if UPLO = 'L'
!&gt;       ( L21  I ) (  0  A22 ) (  0      I     )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt; Note that U**H denotes the conjugate transpose of U.
!&gt;
!&gt; ZLAHEF_ROOK is an auxiliary routine called by ZHETRF_ROOK. It uses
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, A contains details of the partial factorization.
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
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt; </pre> <h3>subroutine zlasyf_rook (character uplo, integer n, integer nb, integer kb, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldw, * ) w, integer ldw, integer info)</h3>
<p><b>ZLASYF_ROOK</b> computes a partial factorization of a complex symmetric matrix using the bounded Bunch-Kaufman (&quot;rook&quot;) diagonal pivoting method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASYF_ROOK computes a partial factorization of a complex symmetric
!&gt; matrix A using the bounded Bunch-Kaufman () diagonal
!&gt; pivoting method. The partial factorization has the form:
!&gt;
!&gt; A  =  ( I  U12 ) ( A11  0  ) (  I       0    )  if UPLO = 'U', or:
!&gt;       ( 0  U22 ) (  0   D  ) ( U12**T U22**T )
!&gt;
!&gt; A  =  ( L11  0 ) (  D   0  ) ( L11**T L21**T )  if UPLO = 'L'
!&gt;       ( L21  I ) (  0  A22 ) (  0       I    )
!&gt;
!&gt; where the order of D is at most NB. The actual order is returned in
!&gt; the argument KB, and is either NB or NB-1, or N if N &lt;= NB.
!&gt;
!&gt; ZLASYF_ROOK is an auxiliary routine called by ZSYTRF_ROOK. It uses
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n-by-n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n-by-n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, A contains details of the partial factorization.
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
!&gt;          &gt; 0: if INFO = k, D(k,k) is exactly zero.  The factorization
!&gt;               has been completed, but the block diagonal matrix D is
!&gt;               exactly singular.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2013,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt;  September 2007, Sven Hammarling, Nicholas J. Higham, Craig Lucas,
!&gt;                  School of Mathematics,
!&gt;                  University of Manchester
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
