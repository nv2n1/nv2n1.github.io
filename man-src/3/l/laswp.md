---
title: "laswp(3)"
name: "laswp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laswp/"
description: "laswp – laswp: swap permutation"
---

<p>laswp – laswp: swap permutation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claswp (n, a, lda, k1, k2, ipiv, incx) CLASWP performs a series of row interchanges on a general rectangular matrix. subroutine dlaswp (n, a, lda, k1, k2, ipiv, incx) DLASWP performs a series of row interchanges on a general rectangular matrix. subroutine slaswp (n, a, lda, k1, k2, ipiv, incx) SLASWP performs a series of row interchanges on a general rectangular matrix. subroutine zlaswp (n, a, lda, k1, k2, ipiv, incx) ZLASWP performs a series of row interchanges on a general rectangular matrix.</p> <h2>Function Documentation</h2> <h3>subroutine claswp (integer n, complex, dimension( lda, * ) a, integer lda, integer k1, integer k2, integer, dimension( * ) ipiv, integer incx)</h3>
<p><b>CLASWP</b> performs a series of row interchanges on a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASWP performs a series of row interchanges on the matrix A.
!&gt; One row interchange is initiated for each of rows K1 through K2 of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the matrix of column dimension N to which the row
!&gt;          interchanges will be applied.
!&gt;          On exit, the permuted matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt; </pre>
<p><i>K1</i></p>

<pre>!&gt;          K1 is INTEGER
!&gt;          The first element of IPIV for which a row interchange will
!&gt;          be done.
!&gt; </pre>
<p><i>K2</i></p>

<pre>!&gt;          K2 is INTEGER
!&gt;          (K2-K1+1) is the number of elements of IPIV for which a row
!&gt;          interchange will be done.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (K1+(K2-K1)*abs(INCX))
!&gt;          The vector of pivot indices. Only the elements in positions
!&gt;          K1 through K1+(K2-K1)*abs(INCX) of IPIV are accessed.
!&gt;          IPIV(K1+(K-K1)*abs(INCX)) = L implies rows K and L are to be
!&gt;          interchanged.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of IPIV. If INCX
!&gt;          is negative, the pivots are applied in reverse order.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by
!&gt;   R. C. Whaley, Computer Science Dept., Univ. of Tenn., Knoxville, USA
!&gt; </pre> <h3>subroutine dlaswp (integer n, double precision, dimension( lda, * ) a, integer lda, integer k1, integer k2, integer, dimension( * ) ipiv, integer incx)</h3>
<p><b>DLASWP</b> performs a series of row interchanges on a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASWP performs a series of row interchanges on the matrix A.
!&gt; One row interchange is initiated for each of rows K1 through K2 of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the matrix of column dimension N to which the row
!&gt;          interchanges will be applied.
!&gt;          On exit, the permuted matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt; </pre>
<p><i>K1</i></p>

<pre>!&gt;          K1 is INTEGER
!&gt;          The first element of IPIV for which a row interchange will
!&gt;          be done.
!&gt; </pre>
<p><i>K2</i></p>

<pre>!&gt;          K2 is INTEGER
!&gt;          (K2-K1+1) is the number of elements of IPIV for which a row
!&gt;          interchange will be done.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (K1+(K2-K1)*abs(INCX))
!&gt;          The vector of pivot indices. Only the elements in positions
!&gt;          K1 through K1+(K2-K1)*abs(INCX) of IPIV are accessed.
!&gt;          IPIV(K1+(K-K1)*abs(INCX)) = L implies rows K and L are to be
!&gt;          interchanged.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of IPIV. If INCX
!&gt;          is negative, the pivots are applied in reverse order.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by
!&gt;   R. C. Whaley, Computer Science Dept., Univ. of Tenn., Knoxville, USA
!&gt; </pre> <h3>subroutine slaswp (integer n, real, dimension( lda, * ) a, integer lda, integer k1, integer k2, integer, dimension( * ) ipiv, integer incx)</h3>
<p><b>SLASWP</b> performs a series of row interchanges on a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASWP performs a series of row interchanges on the matrix A.
!&gt; One row interchange is initiated for each of rows K1 through K2 of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the matrix of column dimension N to which the row
!&gt;          interchanges will be applied.
!&gt;          On exit, the permuted matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt; </pre>
<p><i>K1</i></p>

<pre>!&gt;          K1 is INTEGER
!&gt;          The first element of IPIV for which a row interchange will
!&gt;          be done.
!&gt; </pre>
<p><i>K2</i></p>

<pre>!&gt;          K2 is INTEGER
!&gt;          (K2-K1+1) is the number of elements of IPIV for which a row
!&gt;          interchange will be done.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (K1+(K2-K1)*abs(INCX))
!&gt;          The vector of pivot indices. Only the elements in positions
!&gt;          K1 through K1+(K2-K1)*abs(INCX) of IPIV are accessed.
!&gt;          IPIV(K1+(K-K1)*abs(INCX)) = L implies rows K and L are to be
!&gt;          interchanged.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of IPIV. If INCX
!&gt;          is negative, the pivots are applied in reverse order.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by
!&gt;   R. C. Whaley, Computer Science Dept., Univ. of Tenn., Knoxville, USA
!&gt; </pre> <h3>subroutine zlaswp (integer n, complex*16, dimension( lda, * ) a, integer lda, integer k1, integer k2, integer, dimension( * ) ipiv, integer incx)</h3>
<p><b>ZLASWP</b> performs a series of row interchanges on a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASWP performs a series of row interchanges on the matrix A.
!&gt; One row interchange is initiated for each of rows K1 through K2 of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the matrix of column dimension N to which the row
!&gt;          interchanges will be applied.
!&gt;          On exit, the permuted matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt; </pre>
<p><i>K1</i></p>

<pre>!&gt;          K1 is INTEGER
!&gt;          The first element of IPIV for which a row interchange will
!&gt;          be done.
!&gt; </pre>
<p><i>K2</i></p>

<pre>!&gt;          K2 is INTEGER
!&gt;          (K2-K1+1) is the number of elements of IPIV for which a row
!&gt;          interchange will be done.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (K1+(K2-K1)*abs(INCX))
!&gt;          The vector of pivot indices. Only the elements in positions
!&gt;          K1 through K1+(K2-K1)*abs(INCX) of IPIV are accessed.
!&gt;          IPIV(K1+(K-K1)*abs(INCX)) = L implies rows K and L are to be
!&gt;          interchanged.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive values of IPIV. If INCX
!&gt;          is negative, the pivots are applied in reverse order.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by
!&gt;   R. C. Whaley, Computer Science Dept., Univ. of Tenn., Knoxville, USA
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
