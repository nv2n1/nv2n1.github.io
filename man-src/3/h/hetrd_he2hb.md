---
title: "hetrd_he2hb(3)"
name: "hetrd_he2hb"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hetrd_he2hb/"
description: "hetrd_he2hb – {he,sy}trd_he2hb: full to band (1st stage)"
---

<p>hetrd_he2hb – {he,sy}trd_he2hb: full to band (1st stage)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chetrd_he2hb (uplo, n, kd, a, lda, ab, ldab, tau, work, lwork, info) CHETRD_HE2HB subroutine dsytrd_sy2sb (uplo, n, kd, a, lda, ab, ldab, tau, work, lwork, info) DSYTRD_SY2SB subroutine ssytrd_sy2sb (uplo, n, kd, a, lda, ab, ldab, tau, work, lwork, info) SSYTRD_SY2SB subroutine zhetrd_he2hb (uplo, n, kd, a, lda, ab, ldab, tau, work, lwork, info) ZHETRD_HE2HB</p> <h2>Function Documentation</h2> <h3>subroutine chetrd_he2hb (character uplo, integer n, integer kd, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( * ) tau, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CHETRD_HE2HB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHETRD_HE2HB reduces a complex Hermitian matrix A to complex Hermitian
!&gt; band-diagonal form AB by a unitary similarity transformation:
!&gt; Q**H * A * Q = AB.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the reduced matrix if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt;          The reduced matrix is stored in the array AB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the unitary
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the unitary matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On exit, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, or if LWORK = -1,
!&gt;          WORK(1) returns the size of LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK which should be calculated
!&gt;          by a workspace query.
!&gt;          If N &lt;= KD+1, LWORK &gt;= 1, else LWORK = MAX(1, LWORK_QUERY).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK_QUERY = N*KD + N*max(KD,FACTOPTNB) + 2*KD*KD
!&gt;          where FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice otherwise
!&gt;          putting LWORK=-1 will provide the size of WORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation 
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure 
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196 
!&gt;
!&gt; </pre> 
<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(k)**H . . . H(2)**H H(1)**H, where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i+kd-1) = 0 and v(i+kd) = 1; conjg(v(i+kd+1:n)) is stored on exit in
!&gt;  A(i,i+kd+1:n), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(kd+1:i) = 0 and v(i+kd+1) = 1; v(i+kd+2:n) is stored on exit in
!&gt;  A(i+kd+2:n,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  ab  ab/v1  v1      v1     v1    )              (  ab                            )
!&gt;    (      ab     ab/v2   v2     v2    )              (  ab/v1  ab                     )
!&gt;    (             ab      ab/v3  v3    )              (  v1     ab/v2  ab              )
!&gt;    (                     ab     ab/v4 )              (  v1     v2     ab/v3  ab       )
!&gt;    (                            ab    )              (  v1     v2     v3     ab/v4 ab )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; .fi</pre>
 <h3>subroutine dsytrd_sy2sb (character uplo, integer n, integer kd, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) tau, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DSYTRD_SY2SB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYTRD_SY2SB reduces a real symmetric matrix A to real symmetric
!&gt; band-diagonal form AB by a orthogonal similarity transformation:
!&gt; Q**T * A * Q = AB.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the reduced matrix if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt;          The reduced matrix is stored in the array AB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the orthogonal
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the orthogonal matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On exit, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, or if LWORK = -1,
!&gt;          WORK(1) returns the size of LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK which should be calculated
!&gt;          by a workspace query.
!&gt;          If N &lt;= KD+1, LWORK &gt;= 1, else LWORK = MAX(1, LWORK_QUERY)
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK_QUERY = N*KD + N*max(KD,FACTOPTNB) + 2*KD*KD
!&gt;          where FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice otherwise
!&gt;          putting LWORK=-1 will provide the size of WORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation 
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure 
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196 
!&gt;
!&gt; </pre> 
<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(k)**T . . . H(2)**T H(1)**T, where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i+kd-1) = 0 and v(i+kd) = 1; conjg(v(i+kd+1:n)) is stored on exit in
!&gt;  A(i,i+kd+1:n), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(kd+1:i) = 0 and v(i+kd+1) = 1; v(i+kd+2:n) is stored on exit in
!&gt;  A(i+kd+2:n,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  ab  ab/v1  v1      v1     v1    )              (  ab                            )
!&gt;    (      ab     ab/v2   v2     v2    )              (  ab/v1  ab                     )
!&gt;    (             ab      ab/v3  v3    )              (  v1     ab/v2  ab              )
!&gt;    (                     ab     ab/v4 )              (  v1     v2     ab/v3  ab       )
!&gt;    (                            ab    )              (  v1     v2     v3     ab/v4 ab )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; .fi</pre>
 <h3>subroutine ssytrd_sy2sb (character uplo, integer n, integer kd, real, dimension( lda, * ) a, integer lda, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) tau, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SSYTRD_SY2SB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYTRD_SY2SB reduces a real symmetric matrix A to real symmetric
!&gt; band-diagonal form AB by a orthogonal similarity transformation:
!&gt; Q**T * A * Q = AB.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the reduced matrix if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt;          The reduced matrix is stored in the array AB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the orthogonal
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the orthogonal matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On exit, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt;          On exit, if INFO = 0, or if LWORK = -1,
!&gt;          WORK(1) returns the size of LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK which should be calculated
!&gt;          by a workspace query.
!&gt;          If N &lt;= KD+1, LWORK &gt;= 1, else LWORK = MAX(1, LWORK_QUERY)
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK_QUERY = N*KD + N*max(KD,FACTOPTNB) + 2*KD*KD
!&gt;          where FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice otherwise
!&gt;          putting LWORK=-1 will provide the size of WORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation 
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure 
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196 
!&gt;
!&gt; </pre> 
<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(k)**T . . . H(2)**T H(1)**T, where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i+kd-1) = 0 and v(i+kd) = 1; conjg(v(i+kd+1:n)) is stored on exit in
!&gt;  A(i,i+kd+1:n), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(kd+1:i) = 0 and v(i+kd+1) = 1; v(i+kd+2:n) is stored on exit in
!&gt;  A(i+kd+2:n,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  ab  ab/v1  v1      v1     v1    )              (  ab                            )
!&gt;    (      ab     ab/v2   v2     v2    )              (  ab/v1  ab                     )
!&gt;    (             ab      ab/v3  v3    )              (  v1     ab/v2  ab              )
!&gt;    (                     ab     ab/v4 )              (  v1     v2     ab/v3  ab       )
!&gt;    (                            ab    )              (  v1     v2     v3     ab/v4 ab )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; .fi</pre>
 <h3>subroutine zhetrd_he2hb (character uplo, integer n, integer kd, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( * ) tau, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZHETRD_HE2HB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHETRD_HE2HB reduces a complex Hermitian matrix A to complex Hermitian
!&gt; band-diagonal form AB by a unitary similarity transformation:
!&gt; Q**H * A * Q = AB.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of superdiagonals of the reduced matrix if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt;          The reduced matrix is stored in the array AB.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if UPLO = 'U', the diagonal and first superdiagonal
!&gt;          of A are overwritten by the corresponding elements of the
!&gt;          tridiagonal matrix T, and the elements above the first
!&gt;          superdiagonal, with the array TAU, represent the unitary
!&gt;          matrix Q as a product of elementary reflectors; if UPLO
!&gt;          = 'L', the diagonal and first subdiagonal of A are over-
!&gt;          written by the corresponding elements of the tridiagonal
!&gt;          matrix T, and the elements below the first subdiagonal, with
!&gt;          the array TAU, represent the unitary matrix Q as a product
!&gt;          of elementary reflectors. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On exit, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (N-KD)
!&gt;          The scalar factors of the elementary reflectors (see Further
!&gt;          Details).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, or if LWORK = -1,
!&gt;          WORK(1) returns the size of LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK which should be calculated
!&gt;          by a workspace query.
!&gt;          If N &lt;= KD+1, LWORK &gt;= 1, else LWORK = MAX(1, LWORK_QUERY).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt;          LWORK_QUERY = N*KD + N*max(KD,FACTOPTNB) + 2*KD*KD
!&gt;          where FACTOPTNB is the blocking used by the QR or LQ
!&gt;          algorithm, usually FACTOPTNB=128 is a good choice otherwise
!&gt;          putting LWORK=-1 will provide the size of WORK.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation 
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure 
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196 
!&gt;
!&gt; </pre> 
<pre>!&gt;
!&gt;  If UPLO = 'U', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(k)**H . . . H(2)**H H(1)**H, where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i+kd-1) = 0 and v(i+kd) = 1; conjg(v(i+kd+1:n)) is stored on exit in
!&gt;  A(i,i+kd+1:n), and tau in TAU(i).
!&gt;
!&gt;  If UPLO = 'L', the matrix Q is represented as a product of elementary
!&gt;  reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(k), where k = n-kd.
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(kd+1:i) = 0 and v(i+kd+1) = 1; v(i+kd+2:n) is stored on exit in
!&gt;  A(i+kd+2:n,i), and tau in TAU(i).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with n = 5:
!&gt;
!&gt;  if UPLO = 'U':                       if UPLO = 'L':
!&gt;
!&gt;    (  ab  ab/v1  v1      v1     v1    )              (  ab                            )
!&gt;    (      ab     ab/v2   v2     v2    )              (  ab/v1  ab                     )
!&gt;    (             ab      ab/v3  v3    )              (  v1     ab/v2  ab              )
!&gt;    (                     ab     ab/v4 )              (  v1     v2     ab/v3  ab       )
!&gt;    (                            ab    )              (  v1     v2     v3     ab/v4 ab )
!&gt;
!&gt;  where d and e denote diagonal and off-diagonal elements of T, and vi
!&gt;  denotes an element of the vector defining H(i).
!&gt; .fi</pre>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
