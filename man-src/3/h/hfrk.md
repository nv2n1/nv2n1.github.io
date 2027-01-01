---
title: "hfrk(3)"
name: "hfrk"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hfrk/"
description: "hfrk – hfrk: Hermitian rank-k update, RFP format"
---

<p>hfrk – hfrk: Hermitian rank-k update, RFP format</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chfrk (transr, uplo, trans, n, k, alpha, a, lda, beta, c) CHFRK performs a Hermitian rank-k operation for matrix in RFP format. subroutine dsfrk (transr, uplo, trans, n, k, alpha, a, lda, beta, c) DSFRK performs a symmetric rank-k operation for matrix in RFP format. subroutine ssfrk (transr, uplo, trans, n, k, alpha, a, lda, beta, c) SSFRK performs a symmetric rank-k operation for matrix in RFP format. subroutine zhfrk (transr, uplo, trans, n, k, alpha, a, lda, beta, c) ZHFRK performs a Hermitian rank-k operation for matrix in RFP format.</p> <h2>Function Documentation</h2> <h3>subroutine chfrk (character transr, character uplo, character trans, integer n, integer k, real alpha, complex, dimension( lda, * ) a, integer lda, real beta, complex, dimension( * ) c)</h3>
<p><b>CHFRK</b> performs a Hermitian rank-k operation for matrix in RFP format.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for C in RFP Format.
!&gt;
!&gt; CHFRK performs one of the Hermitian rank--k operations
!&gt;
!&gt;    C := alpha*A*A**H + beta*C,
!&gt;
!&gt; or
!&gt;
!&gt;    C := alpha*A**H*A + beta*C,
!&gt;
!&gt; where alpha and beta are real scalars, C is an n--by--n Hermitian
!&gt; matrix and A is an n--by--k matrix in the first case and a k--by--n
!&gt; matrix in the second case.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'C':  The Conjugate-transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On  entry,   UPLO  specifies  whether  the  upper  or  lower
!&gt;           triangular  part  of the  array  C  is to be  referenced  as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the  upper triangular part of  C
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the  lower triangular part of  C
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry,  TRANS  specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   C := alpha*A*A**H + beta*C.
!&gt;
!&gt;              TRANS = 'C' or 'c'   C := alpha*A**H*A + beta*C.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N specifies the order of the matrix C.  N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with  TRANS = 'N' or 'n',  K  specifies  the number
!&gt;           of  columns   of  the   matrix   A,   and  on   entry   with
!&gt;           TRANS = 'C' or 'c',  K  specifies  the number of rows of the
!&gt;           matrix A.  K must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,ka)
!&gt;           where KA
!&gt;           is K  when TRANS = 'N' or 'n', and is N otherwise. Before
!&gt;           entry with TRANS = 'N' or 'n', the leading N--by--K part of
!&gt;           the array A must contain the matrix A, otherwise the leading
!&gt;           K--by--N part of the array A must contain the matrix A.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in  the  calling  (sub)  program.   When  TRANS = 'N' or 'n'
!&gt;           then  LDA must be at least  max( 1, n ), otherwise  LDA must
!&gt;           be at least  max( 1, k ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;           On entry, BETA specifies the scalar beta.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (N*(N+1)/2)
!&gt;           On entry, the matrix A in RFP Format. RFP Format is
!&gt;           described by TRANSR, UPLO and N. Note that the imaginary
!&gt;           parts of the diagonal elements need not be set, they are
!&gt;           assumed to be zero, and on exit they are set to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsfrk (character transr, character uplo, character trans, integer n, integer k, double precision alpha, double precision, dimension( lda, * ) a, integer lda, double precision beta, double precision, dimension( * ) c)</h3>
<p><b>DSFRK</b> performs a symmetric rank-k operation for matrix in RFP format.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for C in RFP Format.
!&gt;
!&gt; DSFRK performs one of the symmetric rank--k operations
!&gt;
!&gt;    C := alpha*A*A**T + beta*C,
!&gt;
!&gt; or
!&gt;
!&gt;    C := alpha*A**T*A + beta*C,
!&gt;
!&gt; where alpha and beta are real scalars, C is an n--by--n symmetric
!&gt; matrix and A is an n--by--k matrix in the first case and a k--by--n
!&gt; matrix in the second case.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'T':  The Transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On  entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array C is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of C
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of C
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   C := alpha*A*A**T + beta*C.
!&gt;
!&gt;              TRANS = 'T' or 't'   C := alpha*A**T*A + beta*C.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix C. N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with TRANS = 'N' or 'n', K specifies the number
!&gt;           of  columns of the matrix A, and on entry with TRANS = 'T'
!&gt;           or 't', K specifies the number of rows of the matrix A. K
!&gt;           must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,ka)
!&gt;           where KA
!&gt;           is K  when TRANS = 'N' or 'n', and is N otherwise. Before
!&gt;           entry with TRANS = 'N' or 'n', the leading N--by--K part of
!&gt;           the array A must contain the matrix A, otherwise the leading
!&gt;           K--by--N part of the array A must contain the matrix A.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in  the  calling  (sub)  program.   When  TRANS = 'N' or 'n'
!&gt;           then  LDA must be at least  max( 1, n ), otherwise  LDA must
!&gt;           be at least  max( 1, k ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;           On entry, BETA specifies the scalar beta.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (NT)
!&gt;           NT = N*(N+1)/2. On entry, the symmetric matrix C in RFP
!&gt;           Format. RFP Format is described by TRANSR, UPLO and N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssfrk (character transr, character uplo, character trans, integer n, integer k, real alpha, real, dimension( lda, * ) a, integer lda, real beta, real, dimension( * ) c)</h3>
<p><b>SSFRK</b> performs a symmetric rank-k operation for matrix in RFP format.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for C in RFP Format.
!&gt;
!&gt; SSFRK performs one of the symmetric rank--k operations
!&gt;
!&gt;    C := alpha*A*A**T + beta*C,
!&gt;
!&gt; or
!&gt;
!&gt;    C := alpha*A**T*A + beta*C,
!&gt;
!&gt; where alpha and beta are real scalars, C is an n--by--n symmetric
!&gt; matrix and A is an n--by--k matrix in the first case and a k--by--n
!&gt; matrix in the second case.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'T':  The Transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On  entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array C is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of C
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of C
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   C := alpha*A*A**T + beta*C.
!&gt;
!&gt;              TRANS = 'T' or 't'   C := alpha*A**T*A + beta*C.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix C. N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with TRANS = 'N' or 'n', K specifies the number
!&gt;           of  columns of the matrix A, and on entry with TRANS = 'T'
!&gt;           or 't', K specifies the number of rows of the matrix A. K
!&gt;           must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,ka)
!&gt;           where KA
!&gt;           is K  when TRANS = 'N' or 'n', and is N otherwise. Before
!&gt;           entry with TRANS = 'N' or 'n', the leading N--by--K part of
!&gt;           the array A must contain the matrix A, otherwise the leading
!&gt;           K--by--N part of the array A must contain the matrix A.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in  the  calling  (sub)  program.   When  TRANS = 'N' or 'n'
!&gt;           then  LDA must be at least  max( 1, n ), otherwise  LDA must
!&gt;           be at least  max( 1, k ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;           On entry, BETA specifies the scalar beta.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (NT)
!&gt;           NT = N*(N+1)/2. On entry, the symmetric matrix C in RFP
!&gt;           Format. RFP Format is described by TRANSR, UPLO and N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhfrk (character transr, character uplo, character trans, integer n, integer k, double precision alpha, complex*16, dimension( lda, * ) a, integer lda, double precision beta, complex*16, dimension( * ) c)</h3>
<p><b>ZHFRK</b> performs a Hermitian rank-k operation for matrix in RFP format.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for C in RFP Format.
!&gt;
!&gt; ZHFRK performs one of the Hermitian rank--k operations
!&gt;
!&gt;    C := alpha*A*A**H + beta*C,
!&gt;
!&gt; or
!&gt;
!&gt;    C := alpha*A**H*A + beta*C,
!&gt;
!&gt; where alpha and beta are real scalars, C is an n--by--n Hermitian
!&gt; matrix and A is an n--by--k matrix in the first case and a k--by--n
!&gt; matrix in the second case.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'C':  The Conjugate-transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On  entry,   UPLO  specifies  whether  the  upper  or  lower
!&gt;           triangular  part  of the  array  C  is to be  referenced  as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the  upper triangular part of  C
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the  lower triangular part of  C
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry,  TRANS  specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   C := alpha*A*A**H + beta*C.
!&gt;
!&gt;              TRANS = 'C' or 'c'   C := alpha*A**H*A + beta*C.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N specifies the order of the matrix C.  N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with  TRANS = 'N' or 'n',  K  specifies  the number
!&gt;           of  columns   of  the   matrix   A,   and  on   entry   with
!&gt;           TRANS = 'C' or 'c',  K  specifies  the number of rows of the
!&gt;           matrix A.  K must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,ka)
!&gt;           where KA
!&gt;           is K  when TRANS = 'N' or 'n', and is N otherwise. Before
!&gt;           entry with TRANS = 'N' or 'n', the leading N--by--K part of
!&gt;           the array A must contain the matrix A, otherwise the leading
!&gt;           K--by--N part of the array A must contain the matrix A.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in  the  calling  (sub)  program.   When  TRANS = 'N' or 'n'
!&gt;           then  LDA must be at least  max( 1, n ), otherwise  LDA must
!&gt;           be at least  max( 1, k ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;           On entry, BETA specifies the scalar beta.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;           On entry, the matrix A in RFP Format. RFP Format is
!&gt;           described by TRANSR, UPLO and N. Note that the imaginary
!&gt;           parts of the diagonal elements need not be set, they are
!&gt;           assumed to be zero, and on exit they are set to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
