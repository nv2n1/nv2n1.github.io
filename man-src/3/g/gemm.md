---
title: "gemm(3)"
name: "gemm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gemm/"
description: "gemm – gemm: general matrix-matrix multiply"
---

<p>gemm – gemm: general matrix-matrix multiply</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgemm (transa, transb, m, n, k, alpha, a, lda, b, ldb, beta, c, ldc) CGEMM subroutine dgemm (transa, transb, m, n, k, alpha, a, lda, b, ldb, beta, c, ldc) DGEMM subroutine sgemm (transa, transb, m, n, k, alpha, a, lda, b, ldb, beta, c, ldc) SGEMM subroutine zgemm (transa, transb, m, n, k, alpha, a, lda, b, ldb, beta, c, ldc) ZGEMM</p> <h2>Function Documentation</h2> <h3>subroutine cgemm (character transa, character transb, integer m, integer n, integer k, complex alpha, complex, dimension(lda,*) a, integer lda, complex, dimension(ldb,*) b, integer ldb, complex beta, complex, dimension(ldc,*) c, integer ldc)</h3>
<p><b>CGEMM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEMM  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T   or   op( X ) = X**H,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an m by k matrix,  op( B )  a  k by n matrix and  C an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSA</i></p>
<pre>!&gt;          TRANSA is CHARACTER*1
!&gt;           On entry, TRANSA specifies the form of op( A ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSA = 'N' or 'n',  op( A ) = A.
!&gt;
!&gt;              TRANSA = 'T' or 't',  op( A ) = A**T.
!&gt;
!&gt;              TRANSA = 'C' or 'c',  op( A ) = A**H.
!&gt; </pre>
<p><i>TRANSB</i></p>

<pre>!&gt;          TRANSB is CHARACTER*1
!&gt;           On entry, TRANSB specifies the form of op( B ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSB = 'N' or 'n',  op( B ) = B.
!&gt;
!&gt;              TRANSB = 'T' or 't',  op( B ) = B**T.
!&gt;
!&gt;              TRANSB = 'C' or 'c',  op( B ) = B**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry,  M  specifies  the number  of rows  of the  matrix
!&gt;           op( A )  and of the  matrix  C.  M  must  be at least  zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N  specifies the number  of columns of the matrix
!&gt;           op( B ) and the number of columns of the matrix C. N must be
!&gt;           at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  m  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  m by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, m ), otherwise  LDA must be at
!&gt;           least  max( 1, k ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension ( LDB, kb ), where kb is
!&gt;           n  when  TRANSB = 'N' or 'n',  and is  k  otherwise.
!&gt;           Before entry with  TRANSB = 'N' or 'n',  the leading  k by n
!&gt;           part of the array  B  must contain the matrix  B,  otherwise
!&gt;           the leading  n by k  part of the array  B  must contain  the
!&gt;           matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in the calling (sub) program. When  TRANSB = 'N' or 'n' then
!&gt;           LDB must be at least  max( 1, k ), otherwise  LDB must be at
!&gt;           least  max( 1, n ).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension ( LDC, N )
!&gt;           Before entry, the leading  m by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the array  C  is overwritten by the  m by n  matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 8-February-1989.
!&gt;     Jack Dongarra, Argonne National Laboratory.
!&gt;     Iain Duff, AERE Harwell.
!&gt;     Jeremy Du Croz, Numerical Algorithms Group Ltd.
!&gt;     Sven Hammarling, Numerical Algorithms Group Ltd.
!&gt; </pre> <h3>subroutine dgemm (character transa, character transb, integer m, integer n, integer k, double precision alpha, double precision, dimension(lda,*) a, integer lda, double precision, dimension(ldb,*) b, integer ldb, double precision beta, double precision, dimension(ldc,*) c, integer ldc)</h3>
<p><b>DGEMM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEMM  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an m by k matrix,  op( B )  a  k by n matrix and  C an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSA</i></p>
<pre>!&gt;          TRANSA is CHARACTER*1
!&gt;           On entry, TRANSA specifies the form of op( A ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSA = 'N' or 'n',  op( A ) = A.
!&gt;
!&gt;              TRANSA = 'T' or 't',  op( A ) = A**T.
!&gt;
!&gt;              TRANSA = 'C' or 'c',  op( A ) = A**T.
!&gt; </pre>
<p><i>TRANSB</i></p>

<pre>!&gt;          TRANSB is CHARACTER*1
!&gt;           On entry, TRANSB specifies the form of op( B ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSB = 'N' or 'n',  op( B ) = B.
!&gt;
!&gt;              TRANSB = 'T' or 't',  op( B ) = B**T.
!&gt;
!&gt;              TRANSB = 'C' or 'c',  op( B ) = B**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry,  M  specifies  the number  of rows  of the  matrix
!&gt;           op( A )  and of the  matrix  C.  M  must  be at least  zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N  specifies the number  of columns of the matrix
!&gt;           op( B ) and the number of columns of the matrix C. N must be
!&gt;           at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  m  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  m by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, m ), otherwise  LDA must be at
!&gt;           least  max( 1, k ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension ( LDB, kb ), where kb is
!&gt;           n  when  TRANSB = 'N' or 'n',  and is  k  otherwise.
!&gt;           Before entry with  TRANSB = 'N' or 'n',  the leading  k by n
!&gt;           part of the array  B  must contain the matrix  B,  otherwise
!&gt;           the leading  n by k  part of the array  B  must contain  the
!&gt;           matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in the calling (sub) program. When  TRANSB = 'N' or 'n' then
!&gt;           LDB must be at least  max( 1, k ), otherwise  LDB must be at
!&gt;           least  max( 1, n ).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION.
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension ( LDC, N )
!&gt;           Before entry, the leading  m by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the array  C  is overwritten by the  m by n  matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 8-February-1989.
!&gt;     Jack Dongarra, Argonne National Laboratory.
!&gt;     Iain Duff, AERE Harwell.
!&gt;     Jeremy Du Croz, Numerical Algorithms Group Ltd.
!&gt;     Sven Hammarling, Numerical Algorithms Group Ltd.
!&gt; </pre> <h3>subroutine sgemm (character transa, character transb, integer m, integer n, integer k, real alpha, real, dimension(lda,*) a, integer lda, real, dimension(ldb,*) b, integer ldb, real beta, real, dimension(ldc,*) c, integer ldc)</h3>
<p><b>SGEMM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEMM  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an m by k matrix,  op( B )  a  k by n matrix and  C an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSA</i></p>
<pre>!&gt;          TRANSA is CHARACTER*1
!&gt;           On entry, TRANSA specifies the form of op( A ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSA = 'N' or 'n',  op( A ) = A.
!&gt;
!&gt;              TRANSA = 'T' or 't',  op( A ) = A**T.
!&gt;
!&gt;              TRANSA = 'C' or 'c',  op( A ) = A**T.
!&gt; </pre>
<p><i>TRANSB</i></p>

<pre>!&gt;          TRANSB is CHARACTER*1
!&gt;           On entry, TRANSB specifies the form of op( B ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSB = 'N' or 'n',  op( B ) = B.
!&gt;
!&gt;              TRANSB = 'T' or 't',  op( B ) = B**T.
!&gt;
!&gt;              TRANSB = 'C' or 'c',  op( B ) = B**T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry,  M  specifies  the number  of rows  of the  matrix
!&gt;           op( A )  and of the  matrix  C.  M  must  be at least  zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N  specifies the number  of columns of the matrix
!&gt;           op( B ) and the number of columns of the matrix C. N must be
!&gt;           at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  m  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  m by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, m ), otherwise  LDA must be at
!&gt;           least  max( 1, k ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension ( LDB, kb ), where kb is
!&gt;           n  when  TRANSB = 'N' or 'n',  and is  k  otherwise.
!&gt;           Before entry with  TRANSB = 'N' or 'n',  the leading  k by n
!&gt;           part of the array  B  must contain the matrix  B,  otherwise
!&gt;           the leading  n by k  part of the array  B  must contain  the
!&gt;           matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in the calling (sub) program. When  TRANSB = 'N' or 'n' then
!&gt;           LDB must be at least  max( 1, k ), otherwise  LDB must be at
!&gt;           least  max( 1, n ).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension ( LDC, N )
!&gt;           Before entry, the leading  m by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the array  C  is overwritten by the  m by n  matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 8-February-1989.
!&gt;     Jack Dongarra, Argonne National Laboratory.
!&gt;     Iain Duff, AERE Harwell.
!&gt;     Jeremy Du Croz, Numerical Algorithms Group Ltd.
!&gt;     Sven Hammarling, Numerical Algorithms Group Ltd.
!&gt; </pre> <h3>subroutine zgemm (character transa, character transb, integer m, integer n, integer k, complex*16 alpha, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(ldb,*) b, integer ldb, complex*16 beta, complex*16, dimension(ldc,*) c, integer ldc)</h3>
<p><b>ZGEMM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEMM  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T   or   op( X ) = X**H,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an m by k matrix,  op( B )  a  k by n matrix and  C an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSA</i></p>
<pre>!&gt;          TRANSA is CHARACTER*1
!&gt;           On entry, TRANSA specifies the form of op( A ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSA = 'N' or 'n',  op( A ) = A.
!&gt;
!&gt;              TRANSA = 'T' or 't',  op( A ) = A**T.
!&gt;
!&gt;              TRANSA = 'C' or 'c',  op( A ) = A**H.
!&gt; </pre>
<p><i>TRANSB</i></p>

<pre>!&gt;          TRANSB is CHARACTER*1
!&gt;           On entry, TRANSB specifies the form of op( B ) to be used in
!&gt;           the matrix multiplication as follows:
!&gt;
!&gt;              TRANSB = 'N' or 'n',  op( B ) = B.
!&gt;
!&gt;              TRANSB = 'T' or 't',  op( B ) = B**T.
!&gt;
!&gt;              TRANSB = 'C' or 'c',  op( B ) = B**H.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry,  M  specifies  the number  of rows  of the  matrix
!&gt;           op( A )  and of the  matrix  C.  M  must  be at least  zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N  specifies the number  of columns of the matrix
!&gt;           op( B ) and the number of columns of the matrix C. N must be
!&gt;           at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  m  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  m by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, m ), otherwise  LDA must be at
!&gt;           least  max( 1, k ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension ( LDB, kb ), where kb is
!&gt;           n  when  TRANSB = 'N' or 'n',  and is  k  otherwise.
!&gt;           Before entry with  TRANSB = 'N' or 'n',  the leading  k by n
!&gt;           part of the array  B  must contain the matrix  B,  otherwise
!&gt;           the leading  n by k  part of the array  B  must contain  the
!&gt;           matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in the calling (sub) program. When  TRANSB = 'N' or 'n' then
!&gt;           LDB must be at least  max( 1, k ), otherwise  LDB must be at
!&gt;           least  max( 1, n ).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension ( LDC, N )
!&gt;           Before entry, the leading  m by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the array  C  is overwritten by the  m by n  matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 8-February-1989.
!&gt;     Jack Dongarra, Argonne National Laboratory.
!&gt;     Iain Duff, AERE Harwell.
!&gt;     Jeremy Du Croz, Numerical Algorithms Group Ltd.
!&gt;     Sven Hammarling, Numerical Algorithms Group Ltd.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
