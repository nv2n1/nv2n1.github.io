---
title: "lauu2(3)"
name: "lauu2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lauu2/"
description: "lauu2 – lauu2: triangular multiply: U^H U, level 2"
---

<p>lauu2 – lauu2: triangular multiply: U^H U, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clauu2 (uplo, n, a, lda, info) CLAUU2 computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm). subroutine dlauu2 (uplo, n, a, lda, info) DLAUU2 computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm). subroutine slauu2 (uplo, n, a, lda, info) SLAUU2 computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm). subroutine zlauu2 (uplo, n, a, lda, info) ZLAUU2 computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine clauu2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CLAUU2</b> computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAUU2 computes the product U * U**H or L**H * L, where the triangular
!&gt; factor U or L is stored in the upper or lower triangular part of
!&gt; the array A.
!&gt;
!&gt; If UPLO = 'U' or 'u' then the upper triangle of the result is stored,
!&gt; overwriting the factor U in A.
!&gt; If UPLO = 'L' or 'l' then the lower triangle of the result is stored,
!&gt; overwriting the factor L in A.
!&gt;
!&gt; This is the unblocked form of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the triangular factor stored in the array A
!&gt;          is upper or lower triangular:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the triangular factor U or L.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L.
!&gt;          On exit, if UPLO = 'U', the upper triangle of A is
!&gt;          overwritten with the upper triangle of the product U * U**H;
!&gt;          if UPLO = 'L', the lower triangle of A is overwritten with
!&gt;          the lower triangle of the product L**H * L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlauu2 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DLAUU2</b> computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAUU2 computes the product U * U**T or L**T * L, where the triangular
!&gt; factor U or L is stored in the upper or lower triangular part of
!&gt; the array A.
!&gt;
!&gt; If UPLO = 'U' or 'u' then the upper triangle of the result is stored,
!&gt; overwriting the factor U in A.
!&gt; If UPLO = 'L' or 'l' then the lower triangle of the result is stored,
!&gt; overwriting the factor L in A.
!&gt;
!&gt; This is the unblocked form of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the triangular factor stored in the array A
!&gt;          is upper or lower triangular:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the triangular factor U or L.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L.
!&gt;          On exit, if UPLO = 'U', the upper triangle of A is
!&gt;          overwritten with the upper triangle of the product U * U**T;
!&gt;          if UPLO = 'L', the lower triangle of A is overwritten with
!&gt;          the lower triangle of the product L**T * L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slauu2 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>SLAUU2</b> computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAUU2 computes the product U * U**T or L**T * L, where the triangular
!&gt; factor U or L is stored in the upper or lower triangular part of
!&gt; the array A.
!&gt;
!&gt; If UPLO = 'U' or 'u' then the upper triangle of the result is stored,
!&gt; overwriting the factor U in A.
!&gt; If UPLO = 'L' or 'l' then the lower triangle of the result is stored,
!&gt; overwriting the factor L in A.
!&gt;
!&gt; This is the unblocked form of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the triangular factor stored in the array A
!&gt;          is upper or lower triangular:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the triangular factor U or L.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L.
!&gt;          On exit, if UPLO = 'U', the upper triangle of A is
!&gt;          overwritten with the upper triangle of the product U * U**T;
!&gt;          if UPLO = 'L', the lower triangle of A is overwritten with
!&gt;          the lower triangle of the product L**T * L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlauu2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZLAUU2</b> computes the product UUH or LHL, where U and L are upper or lower triangular matrices (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAUU2 computes the product U * U**H or L**H * L, where the triangular
!&gt; factor U or L is stored in the upper or lower triangular part of
!&gt; the array A.
!&gt;
!&gt; If UPLO = 'U' or 'u' then the upper triangle of the result is stored,
!&gt; overwriting the factor U in A.
!&gt; If UPLO = 'L' or 'l' then the lower triangle of the result is stored,
!&gt; overwriting the factor L in A.
!&gt;
!&gt; This is the unblocked form of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the triangular factor stored in the array A
!&gt;          is upper or lower triangular:
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the triangular factor U or L.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L.
!&gt;          On exit, if UPLO = 'U', the upper triangle of A is
!&gt;          overwritten with the upper triangle of the product U * U**H;
!&gt;          if UPLO = 'L', the lower triangle of A is overwritten with
!&gt;          the lower triangle of the product L**H * L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
