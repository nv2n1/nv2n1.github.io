---
title: "gemmtr(3)"
name: "gemmtr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gemmtr/"
description: "gemmtr – gemmtr: general matrix-matrix multiply with triangular output"
---

<p>gemmtr – gemmtr: general matrix-matrix multiply with triangular output</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgemmtr (uplo, transa, transb, n, k, alpha, a, lda, b, ldb, beta, c, ldc) CGEMMTR subroutine dgemmtr (uplo, transa, transb, n, k, alpha, a, lda, b, ldb, beta, c, ldc) DGEMMTR subroutine sgemmtr (uplo, transa, transb, n, k, alpha, a, lda, b, ldb, beta, c, ldc) SGEMMTR subroutine zgemmtr (uplo, transa, transb, n, k, alpha, a, lda, b, ldb, beta, c, ldc) ZGEMMTR</p><h2>Detailed Description</h2>
<pre>        @defgroup hemm          {he,sy}mm:      Hermitian/symmetric matrix-matrix multiply
        @defgroup herk          {he,sy}rk:      Hermitian/symmetric rank-k update
        @defgroup her2k         {he,sy}r2k:     Hermitian/symmetric rank-2k update
        @defgroup trmm          trmm:           triangular matrix-matrix multiply
        @defgroup trsm          trsm:           triangular matrix-matrix solve
    @}
</pre> <h2>Function Documentation</h2> <h3>subroutine cgemmtr (character uplo, character transa, character transb, integer n, integer k, complex alpha, complex, dimension(lda,*) a, integer lda, complex, dimension(ldb,*) b, integer ldb, complex beta, complex, dimension(ldc,*) c, integer ldc)</h3>
<p><b>CGEMMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEMMTR  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an n by k matrix,  op( B )  a  k by n matrix and  C an n by n matrix.
!&gt; Thereby, the routine only accesses and updates the upper or lower
!&gt; triangular part of the result matrix C. This behaviour can be used if
!&gt; the resulting matrix C is known to be Hermitian or symmetric.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the lower or the upper
!&gt;           triangular part of C is access and updated.
!&gt;
!&gt;              UPLO = 'L' or 'l', the lower triangular part of C is used.
!&gt;
!&gt;              UPLO = 'U' or 'u', the upper triangular part of C is used.
!&gt; </pre>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N specifies the number of rows and columns of
!&gt;           the matrix C, the number of columns of op(B) and the number
!&gt;           of rows of op(A).  N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  n  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  n by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, n ), otherwise  LDA must be at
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

<pre>!&gt;          BETA is COMPLEX.
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension ( LDC, N )
!&gt;           Before entry, the leading  n by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the upper or lower triangular part of the matrix
!&gt;           C  is overwritten by the n by n matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, n ).
!&gt; </pre> <p><b>Author</b></p>
<p>Martin Koehler</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 19-July-2023.
!&gt;     Martin Koehler, MPI Magdeburg
!&gt; </pre> <h3>subroutine dgemmtr (character uplo, character transa, character transb, integer n, integer k, double precision alpha, double precision, dimension(lda,*) a, integer lda, double precision, dimension(ldb,*) b, integer ldb, double precision beta, double precision, dimension(ldc,*) c, integer ldc)</h3>
<p><b>DGEMMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEMMTR  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an n by k matrix,  op( B )  a  k by n matrix and  C an n by n matrix.
!&gt; Thereby, the routine only accesses and updates the upper or lower
!&gt; triangular part of the result matrix C. This behaviour can be used if
!&gt; the resulting matrix C is known to be symmetric.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the lower or the upper
!&gt;           triangular part of C is access and updated.
!&gt;
!&gt;              UPLO = 'L' or 'l', the lower triangular part of C is used.
!&gt;
!&gt;              UPLO = 'U' or 'u', the upper triangular part of C is used.
!&gt; </pre>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N specifies the number of rows and columns of
!&gt;           the matrix C, the number of columns of op(B) and the number
!&gt;           of rows of op(A).  N must be at least zero.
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
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  n  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  n by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, n ), otherwise  LDA must be at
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
!&gt;           Before entry, the leading  n by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the upper or lower triangular part of the matrix
!&gt;           C  is overwritten by the n by n matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, n ).
!&gt; </pre> <p><b>Author</b></p>
<p>Martin Koehler</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 19-July-2023.
!&gt;     Martin Koehler, MPI Magdeburg
!&gt; </pre> <h3>subroutine sgemmtr (character uplo, character transa, character transb, integer n, integer k, real alpha, real, dimension(lda,*) a, integer lda, real, dimension(ldb,*) b, integer ldb, real beta, real, dimension(ldc,*) c, integer ldc)</h3>
<p><b>SGEMMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEMMTR  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an n by k matrix,  op( B )  a  k by n matrix and  C an n by n matrix.
!&gt; Thereby, the routine only accesses and updates the upper or lower
!&gt; triangular part of the result matrix C. This behaviour can be used if
!&gt; the resulting matrix C is known to be symmetric.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the lower or the upper
!&gt;           triangular part of C is access and updated.
!&gt;
!&gt;              UPLO = 'L' or 'l', the lower triangular part of C is used.
!&gt;
!&gt;              UPLO = 'U' or 'u', the upper triangular part of C is used.
!&gt; </pre>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N specifies the number of rows and columns of
!&gt;           the matrix C, the number of columns of op(B) and the number
!&gt;           of rows of op(A).  N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  n  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  n by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, n ), otherwise  LDA must be at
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

<pre>!&gt;          BETA is REAL.
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension ( LDC, N )
!&gt;           Before entry, the leading  n by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the upper or lower triangular part of the matrix
!&gt;           C  is overwritten by the n by n matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, n ).
!&gt; </pre> <p><b>Author</b></p>
<p>Martin Koehler</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 19-July-2023.
!&gt;     Martin Koehler, MPI Magdeburg
!&gt; </pre> <h3>subroutine zgemmtr (character uplo, character transa, character transb, integer n, integer k, complex*16 alpha, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(ldb,*) b, integer ldb, complex*16 beta, complex*16, dimension(ldc,*) c, integer ldc)</h3>
<p><b>ZGEMMTR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEMMTR  performs one of the matrix-matrix operations
!&gt;
!&gt;    C := alpha*op( A )*op( B ) + beta*C,
!&gt;
!&gt; where  op( X ) is one of
!&gt;
!&gt;    op( X ) = X   or   op( X ) = X**T,
!&gt;
!&gt; alpha and beta are scalars, and A, B and C are matrices, with op( A )
!&gt; an n by k matrix,  op( B )  a  k by n matrix and  C an n by n matrix.
!&gt; Thereby, the routine only accesses and updates the upper or lower
!&gt; triangular part of the result matrix C. This behaviour can be used if
!&gt; the resulting matrix C is known to be Hermitian or symmetric.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the lower or the upper
!&gt;           triangular part of C is access and updated.
!&gt;
!&gt;              UPLO = 'L' or 'l', the lower triangular part of C is used.
!&gt;
!&gt;              UPLO = 'U' or 'u', the upper triangular part of C is used.
!&gt; </pre>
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry,  N specifies the number of rows and columns of
!&gt;           the matrix C, the number of columns of op(B) and the number
!&gt;           of rows of op(A).  N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry,  K  specifies  the number of columns of the matrix
!&gt;           op( A ) and the number of rows of the matrix op( B ). K must
!&gt;           be at least  zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, ka ), where ka is
!&gt;           k  when  TRANSA = 'N' or 'n',  and is  n  otherwise.
!&gt;           Before entry with  TRANSA = 'N' or 'n',  the leading  n by k
!&gt;           part of the array  A  must contain the matrix  A,  otherwise
!&gt;           the leading  k by m  part of the array  A  must contain  the
!&gt;           matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. When  TRANSA = 'N' or 'n' then
!&gt;           LDA must be at least  max( 1, n ), otherwise  LDA must be at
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

<pre>!&gt;          BETA is COMPLEX*16.
!&gt;           On entry,  BETA  specifies the scalar  beta.  When  BETA  is
!&gt;           supplied as zero then C need not be set on input.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension ( LDC, N )
!&gt;           Before entry, the leading  n by n  part of the array  C must
!&gt;           contain the matrix  C,  except when  beta  is zero, in which
!&gt;           case C need not be set on entry.
!&gt;           On exit, the upper or lower triangular part of the matrix
!&gt;           C  is overwritten by the n by n matrix
!&gt;           ( alpha*op( A )*op( B ) + beta*C ).
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;           On entry, LDC specifies the first dimension of C as declared
!&gt;           in  the  calling  (sub)  program.   LDC  must  be  at  least
!&gt;           max( 1, n ).
!&gt; </pre> <p><b>Author</b></p>
<p>Martin Koehler</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 3 Blas routine.
!&gt;
!&gt;  -- Written on 19-July-2023.
!&gt;     Martin Koehler, MPI Magdeburg
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
