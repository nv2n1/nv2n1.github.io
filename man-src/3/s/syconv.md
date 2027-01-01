---
title: "syconv(3)"
name: "syconv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syconv/"
description: "syconv – syconv: convert to/from L and D from hetrf"
---

<p>syconv – syconv: convert to/from L and D from hetrf</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine csyconv (uplo, way, n, a, lda, ipiv, e, info) CSYCONV subroutine dsyconv (uplo, way, n, a, lda, ipiv, e, info) DSYCONV subroutine ssyconv (uplo, way, n, a, lda, ipiv, e, info) SSYCONV subroutine zsyconv (uplo, way, n, a, lda, ipiv, e, info) ZSYCONV</p> <h2>Function Documentation</h2> <h3>subroutine csyconv (character uplo, character way, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) e, integer info)</h3>
<p><b>CSYCONV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYCONV convert A given by TRF into L and D and vice-versa.
!&gt; Get Non-diag elements of D (returned in workspace) and
!&gt; apply or reverse permutation done in TRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by CSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSYTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;          E stores the supdiagonal/subdiagonal of the symmetric 1-by-1
!&gt;          or 2-by-2 block diagonal matrix D in LDLT.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsyconv (character uplo, character way, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( * ) e, integer info)</h3>
<p><b>DSYCONV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYCONV convert A given by TRF into L and D and vice-versa.
!&gt; Get Non-diag elements of D (returned in workspace) and
!&gt; apply or reverse permutation done in TRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by DSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSYTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          E stores the supdiagonal/subdiagonal of the symmetric 1-by-1
!&gt;          or 2-by-2 block diagonal matrix D in LDLT.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssyconv (character uplo, character way, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( * ) e, integer info)</h3>
<p><b>SSYCONV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYCONV convert A given by TRF into L and D and vice-versa.
!&gt; Get Non-diag elements of D (returned in workspace) and
!&gt; apply or reverse permutation done in TRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by SSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSYTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          E stores the supdiagonal/subdiagonal of the symmetric 1-by-1
!&gt;          or 2-by-2 block diagonal matrix D in LDLT.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsyconv (character uplo, character way, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) e, integer info)</h3>
<p><b>ZSYCONV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYCONV converts A given by ZHETRF into L and D or vice-versa.
!&gt; Get nondiagonal elements of D (returned in workspace) and
!&gt; apply or reverse permutation done in TRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are stored
!&gt;          as an upper or lower triangular matrix.
!&gt;          = 'U':  Upper triangular, form is A = U*D*U**T;
!&gt;          = 'L':  Lower triangular, form is A = L*D*L**T.
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The block diagonal matrix D and the multipliers used to
!&gt;          obtain the factor U or L as computed by ZSYTRF.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSYTRF.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;          E stores the supdiagonal/subdiagonal of the symmetric 1-by-1
!&gt;          or 2-by-2 block diagonal matrix D in LDLT.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
