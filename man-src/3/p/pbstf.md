---
title: "pbstf(3)"
name: "pbstf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbstf/"
description: "pbstf – pbstf: split Cholesky factor, use with hbgst"
---

<p>pbstf – pbstf: split Cholesky factor, use with hbgst</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpbstf (uplo, n, kd, ab, ldab, info) CPBSTF subroutine dpbstf (uplo, n, kd, ab, ldab, info) DPBSTF subroutine spbstf (uplo, n, kd, ab, ldab, info) SPBSTF subroutine zpbstf (uplo, n, kd, ab, ldab, info) ZPBSTF</p> <h2>Function Documentation</h2> <h3>subroutine cpbstf (character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>CPBSTF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPBSTF computes a split Cholesky factorization of a complex
!&gt; Hermitian positive definite band matrix A.
!&gt;
!&gt; This routine is designed to be used in conjunction with CHBGST.
!&gt;
!&gt; The factorization has the form  A = S**H*S  where S is a band matrix
!&gt; of the same bandwidth as A and the following structure:
!&gt;
!&gt;   S = ( U    )
!&gt;       ( M  L )
!&gt;
!&gt; where U is upper triangular of order m = (n+kd)/2, and L is lower
!&gt; triangular of order n-m.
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
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first kd+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the factor S from the split Cholesky
!&gt;          factorization A = S**H*S. See Further Details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, the factorization could not be completed,
!&gt;               because the updated element a(i,i) was negative; the
!&gt;               matrix A is not positive definite.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 7, KD = 2:
!&gt;
!&gt;  S = ( s11  s12  s13                     )
!&gt;      (      s22  s23  s24                )
!&gt;      (           s33  s34                )
!&gt;      (                s44                )
!&gt;      (           s53  s54  s55           )
!&gt;      (                s64  s65  s66      )
!&gt;      (                     s75  s76  s77 )
!&gt;
!&gt;  If UPLO = 'U', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;   *    *   a13  a24  a35  a46  a57   *    *   s13  s24  s53**H s64**H s75**H
!&gt;   *   a12  a23  a34  a45  a56  a67   *   s12  s23  s34  s54**H s65**H s76**H
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11  s22  s33  s44  s55    s66    s77
!&gt;
!&gt;  If UPLO = 'L', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11    s22    s33    s44  s55  s66  s77
!&gt;  a21  a32  a43  a54  a65  a76   *   s12**H s23**H s34**H s54  s65  s76   *
!&gt;  a31  a42  a53  a64  a64   *    *   s13**H s24**H s53    s64  s75   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine; s12**H denotes
!&gt;  conjg(s12); the diagonal elements of S are real.
!&gt; </pre> <h3>subroutine dpbstf (character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>DPBSTF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPBSTF computes a split Cholesky factorization of a real
!&gt; symmetric positive definite band matrix A.
!&gt;
!&gt; This routine is designed to be used in conjunction with DSBGST.
!&gt;
!&gt; The factorization has the form  A = S**T*S  where S is a band matrix
!&gt; of the same bandwidth as A and the following structure:
!&gt;
!&gt;   S = ( U    )
!&gt;       ( M  L )
!&gt;
!&gt; where U is upper triangular of order m = (n+kd)/2, and L is lower
!&gt; triangular of order n-m.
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
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first kd+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the factor S from the split Cholesky
!&gt;          factorization A = S**T*S. See Further Details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, the factorization could not be completed,
!&gt;               because the updated element a(i,i) was negative; the
!&gt;               matrix A is not positive definite.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 7, KD = 2:
!&gt;
!&gt;  S = ( s11  s12  s13                     )
!&gt;      (      s22  s23  s24                )
!&gt;      (           s33  s34                )
!&gt;      (                s44                )
!&gt;      (           s53  s54  s55           )
!&gt;      (                s64  s65  s66      )
!&gt;      (                     s75  s76  s77 )
!&gt;
!&gt;  If UPLO = 'U', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;   *    *   a13  a24  a35  a46  a57   *    *   s13  s24  s53  s64  s75
!&gt;   *   a12  a23  a34  a45  a56  a67   *   s12  s23  s34  s54  s65  s76
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11  s22  s33  s44  s55  s66  s77
!&gt;
!&gt;  If UPLO = 'L', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11  s22  s33  s44  s55  s66  s77
!&gt;  a21  a32  a43  a54  a65  a76   *   s12  s23  s34  s54  s65  s76   *
!&gt;  a31  a42  a53  a64  a64   *    *   s13  s24  s53  s64  s75   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine.
!&gt; </pre> <h3>subroutine spbstf (character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>SPBSTF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPBSTF computes a split Cholesky factorization of a real
!&gt; symmetric positive definite band matrix A.
!&gt;
!&gt; This routine is designed to be used in conjunction with SSBGST.
!&gt;
!&gt; The factorization has the form  A = S**T*S  where S is a band matrix
!&gt; of the same bandwidth as A and the following structure:
!&gt;
!&gt;   S = ( U    )
!&gt;       ( M  L )
!&gt;
!&gt; where U is upper triangular of order m = (n+kd)/2, and L is lower
!&gt; triangular of order n-m.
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
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first kd+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the factor S from the split Cholesky
!&gt;          factorization A = S**T*S. See Further Details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, the factorization could not be completed,
!&gt;               because the updated element a(i,i) was negative; the
!&gt;               matrix A is not positive definite.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 7, KD = 2:
!&gt;
!&gt;  S = ( s11  s12  s13                     )
!&gt;      (      s22  s23  s24                )
!&gt;      (           s33  s34                )
!&gt;      (                s44                )
!&gt;      (           s53  s54  s55           )
!&gt;      (                s64  s65  s66      )
!&gt;      (                     s75  s76  s77 )
!&gt;
!&gt;  If UPLO = 'U', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;   *    *   a13  a24  a35  a46  a57   *    *   s13  s24  s53  s64  s75
!&gt;   *   a12  a23  a34  a45  a56  a67   *   s12  s23  s34  s54  s65  s76
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11  s22  s33  s44  s55  s66  s77
!&gt;
!&gt;  If UPLO = 'L', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11  s22  s33  s44  s55  s66  s77
!&gt;  a21  a32  a43  a54  a65  a76   *   s12  s23  s34  s54  s65  s76   *
!&gt;  a31  a42  a53  a64  a64   *    *   s13  s24  s53  s64  s75   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine.
!&gt; </pre> <h3>subroutine zpbstf (character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, integer info)</h3>
<p><b>ZPBSTF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPBSTF computes a split Cholesky factorization of a complex
!&gt; Hermitian positive definite band matrix A.
!&gt;
!&gt; This routine is designed to be used in conjunction with ZHBGST.
!&gt;
!&gt; The factorization has the form  A = S**H*S  where S is a band matrix
!&gt; of the same bandwidth as A and the following structure:
!&gt;
!&gt;   S = ( U    )
!&gt;       ( M  L )
!&gt;
!&gt; where U is upper triangular of order m = (n+kd)/2, and L is lower
!&gt; triangular of order n-m.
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
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first kd+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the factor S from the split Cholesky
!&gt;          factorization A = S**H*S. See Further Details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, the factorization could not be completed,
!&gt;               because the updated element a(i,i) was negative; the
!&gt;               matrix A is not positive definite.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  N = 7, KD = 2:
!&gt;
!&gt;  S = ( s11  s12  s13                     )
!&gt;      (      s22  s23  s24                )
!&gt;      (           s33  s34                )
!&gt;      (                s44                )
!&gt;      (           s53  s54  s55           )
!&gt;      (                s64  s65  s66      )
!&gt;      (                     s75  s76  s77 )
!&gt;
!&gt;  If UPLO = 'U', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;   *    *   a13  a24  a35  a46  a57   *    *   s13  s24  s53**H s64**H s75**H
!&gt;   *   a12  a23  a34  a45  a56  a67   *   s12  s23  s34  s54**H s65**H s76**H
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11  s22  s33  s44  s55    s66    s77
!&gt;
!&gt;  If UPLO = 'L', the array AB holds:
!&gt;
!&gt;  on entry:                          on exit:
!&gt;
!&gt;  a11  a22  a33  a44  a55  a66  a77  s11    s22    s33    s44  s55  s66  s77
!&gt;  a21  a32  a43  a54  a65  a76   *   s12**H s23**H s34**H s54  s65  s76   *
!&gt;  a31  a42  a53  a64  a64   *    *   s13**H s24**H s53    s64  s75   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine; s12**H denotes
!&gt;  conjg(s12); the diagonal elements of S are real.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
