---
title: "latrz(3)"
name: "latrz"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latrz/"
description: "latrz – latrz: RZ factor step"
---

<p>latrz – latrz: RZ factor step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatrz (m, n, l, a, lda, tau, work) CLATRZ factors an upper trapezoidal matrix by means of unitary transformations. subroutine dlatrz (m, n, l, a, lda, tau, work) DLATRZ factors an upper trapezoidal matrix by means of orthogonal transformations. subroutine slatrz (m, n, l, a, lda, tau, work) SLATRZ factors an upper trapezoidal matrix by means of orthogonal transformations. subroutine zlatrz (m, n, l, a, lda, tau, work) ZLATRZ factors an upper trapezoidal matrix by means of unitary transformations.</p> <h2>Function Documentation</h2> <h3>subroutine clatrz (integer m, integer n, integer l, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) tau, complex, dimension( * ) work)</h3>
<p><b>CLATRZ</b> factors an upper trapezoidal matrix by means of unitary transformations.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATRZ factors the M-by-(M+L) complex upper trapezoidal matrix
!&gt; [ A1 A2 ] = [ A(1:M,1:M) A(1:M,N-L+1:N) ] as ( R  0 ) * Z by means
!&gt; of unitary transformations, where  Z is an (M+L)-by-(M+L) unitary
!&gt; matrix and, R and A1 are M-by-M upper triangular matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix A containing the
!&gt;          meaningful part of the Householder vectors. N-M &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements N-L+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          unitary matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (M)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The factorization is obtained by Householder's method.  The kth
!&gt;  transformation matrix, Z( k ), which is used to introduce zeros into
!&gt;  the ( m - k + 1 )th row of A, is given in the form
!&gt;
!&gt;     Z( k ) = ( I     0   ),
!&gt;              ( 0  T( k ) )
!&gt;
!&gt;  where
!&gt;
!&gt;     T( k ) = I - tau*u( k )*u( k )**H,   u( k ) = (   1    ),
!&gt;                                                 (   0    )
!&gt;                                                 ( z( k ) )
!&gt;
!&gt;  tau is a scalar and z( k ) is an l element vector. tau and z( k )
!&gt;  are chosen to annihilate the elements of the kth row of A2.
!&gt;
!&gt;  The scalar tau is returned in the kth element of TAU and the vector
!&gt;  u( k ) in the kth row of A2, such that the elements of z( k ) are
!&gt;  in  a( k, l + 1 ), ..., a( k, n ). The elements of R are returned in
!&gt;  the upper triangular part of A1.
!&gt;
!&gt;  Z is given by
!&gt;
!&gt;     Z =  Z( 1 ) * Z( 2 ) * ... * Z( m ).
!&gt; </pre> <h3>subroutine dlatrz (integer m, integer n, integer l, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) tau, double precision, dimension( * ) work)</h3>
<p><b>DLATRZ</b> factors an upper trapezoidal matrix by means of orthogonal transformations.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRZ factors the M-by-(M+L) real upper trapezoidal matrix
!&gt; [ A1 A2 ] = [ A(1:M,1:M) A(1:M,N-L+1:N) ] as ( R  0 ) * Z, by means
!&gt; of orthogonal transformations.  Z is an (M+L)-by-(M+L) orthogonal
!&gt; matrix and, R and A1 are M-by-M upper triangular matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix A containing the
!&gt;          meaningful part of the Householder vectors. N-M &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements N-L+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          orthogonal matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (M)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The factorization is obtained by Householder's method.  The kth
!&gt;  transformation matrix, Z( k ), which is used to introduce zeros into
!&gt;  the ( m - k + 1 )th row of A, is given in the form
!&gt;
!&gt;     Z( k ) = ( I     0   ),
!&gt;              ( 0  T( k ) )
!&gt;
!&gt;  where
!&gt;
!&gt;     T( k ) = I - tau*u( k )*u( k )**T,   u( k ) = (   1    ),
!&gt;                                                 (   0    )
!&gt;                                                 ( z( k ) )
!&gt;
!&gt;  tau is a scalar and z( k ) is an l element vector. tau and z( k )
!&gt;  are chosen to annihilate the elements of the kth row of A2.
!&gt;
!&gt;  The scalar tau is returned in the kth element of TAU and the vector
!&gt;  u( k ) in the kth row of A2, such that the elements of z( k ) are
!&gt;  in  a( k, l + 1 ), ..., a( k, n ). The elements of R are returned in
!&gt;  the upper triangular part of A1.
!&gt;
!&gt;  Z is given by
!&gt;
!&gt;     Z =  Z( 1 ) * Z( 2 ) * ... * Z( m ).
!&gt; </pre> <h3>subroutine slatrz (integer m, integer n, integer l, real, dimension( lda, * ) a, integer lda, real, dimension( * ) tau, real, dimension( * ) work)</h3>
<p><b>SLATRZ</b> factors an upper trapezoidal matrix by means of orthogonal transformations.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATRZ factors the M-by-(M+L) real upper trapezoidal matrix
!&gt; [ A1 A2 ] = [ A(1:M,1:M) A(1:M,N-L+1:N) ] as ( R  0 ) * Z, by means
!&gt; of orthogonal transformations.  Z is an (M+L)-by-(M+L) orthogonal
!&gt; matrix and, R and A1 are M-by-M upper triangular matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix A containing the
!&gt;          meaningful part of the Householder vectors. N-M &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements N-L+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          orthogonal matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (M)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The factorization is obtained by Householder's method.  The kth
!&gt;  transformation matrix, Z( k ), which is used to introduce zeros into
!&gt;  the ( m - k + 1 )th row of A, is given in the form
!&gt;
!&gt;     Z( k ) = ( I     0   ),
!&gt;              ( 0  T( k ) )
!&gt;
!&gt;  where
!&gt;
!&gt;     T( k ) = I - tau*u( k )*u( k )**T,   u( k ) = (   1    ),
!&gt;                                                 (   0    )
!&gt;                                                 ( z( k ) )
!&gt;
!&gt;  tau is a scalar and z( k ) is an l element vector. tau and z( k )
!&gt;  are chosen to annihilate the elements of the kth row of A2.
!&gt;
!&gt;  The scalar tau is returned in the kth element of TAU and the vector
!&gt;  u( k ) in the kth row of A2, such that the elements of z( k ) are
!&gt;  in  a( k, l + 1 ), ..., a( k, n ). The elements of R are returned in
!&gt;  the upper triangular part of A1.
!&gt;
!&gt;  Z is given by
!&gt;
!&gt;     Z =  Z( 1 ) * Z( 2 ) * ... * Z( m ).
!&gt; </pre> <h3>subroutine zlatrz (integer m, integer n, integer l, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) tau, complex*16, dimension( * ) work)</h3>
<p><b>ZLATRZ</b> factors an upper trapezoidal matrix by means of unitary transformations.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATRZ factors the M-by-(M+L) complex upper trapezoidal matrix
!&gt; [ A1 A2 ] = [ A(1:M,1:M) A(1:M,N-L+1:N) ] as ( R  0 ) * Z by means
!&gt; of unitary transformations, where  Z is an (M+L)-by-(M+L) unitary
!&gt; matrix and, R and A1 are M-by-M upper triangular matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is INTEGER
!&gt;          The number of columns of the matrix A containing the
!&gt;          meaningful part of the Householder vectors. N-M &gt;= L &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the leading M-by-N upper trapezoidal part of the
!&gt;          array A must contain the matrix to be factorized.
!&gt;          On exit, the leading M-by-M upper triangular part of A
!&gt;          contains the upper triangular matrix R, and elements N-L+1 to
!&gt;          N of the first M rows of A, with the array TAU, represent the
!&gt;          unitary matrix Z as a product of M elementary reflectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (M)
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (M)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The factorization is obtained by Householder's method.  The kth
!&gt;  transformation matrix, Z( k ), which is used to introduce zeros into
!&gt;  the ( m - k + 1 )th row of A, is given in the form
!&gt;
!&gt;     Z( k ) = ( I     0   ),
!&gt;              ( 0  T( k ) )
!&gt;
!&gt;  where
!&gt;
!&gt;     T( k ) = I - tau*u( k )*u( k )**H,   u( k ) = (   1    ),
!&gt;                                                 (   0    )
!&gt;                                                 ( z( k ) )
!&gt;
!&gt;  tau is a scalar and z( k ) is an l element vector. tau and z( k )
!&gt;  are chosen to annihilate the elements of the kth row of A2.
!&gt;
!&gt;  The scalar tau is returned in the kth element of TAU and the vector
!&gt;  u( k ) in the kth row of A2, such that the elements of z( k ) are
!&gt;  in  a( k, l + 1 ), ..., a( k, n ). The elements of R are returned in
!&gt;  the upper triangular part of A1.
!&gt;
!&gt;  Z is given by
!&gt;
!&gt;     Z =  Z( 1 ) * Z( 2 ) * ... * Z( m ).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
