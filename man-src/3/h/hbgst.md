---
title: "hbgst(3)"
name: "hbgst"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbgst/"
description: "hbgst – {hb,sb}gst: reduction to standard form, banded"
---

<p>hbgst – {hb,sb}gst: reduction to standard form, banded</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbgst (vect, uplo, n, ka, kb, ab, ldab, bb, ldbb, x, ldx, work, rwork, info) CHBGST subroutine dsbgst (vect, uplo, n, ka, kb, ab, ldab, bb, ldbb, x, ldx, work, info) DSBGST subroutine ssbgst (vect, uplo, n, ka, kb, ab, ldab, bb, ldbb, x, ldx, work, info) SSBGST subroutine zhbgst (vect, uplo, n, ka, kb, ab, ldab, bb, ldbb, x, ldx, work, rwork, info) ZHBGST</p> <h2>Function Documentation</h2> <h3>subroutine chbgst (character vect, character uplo, integer n, integer ka, integer kb, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldbb, * ) bb, integer ldbb, complex, dimension( ldx, * ) x, integer ldx, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHBGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBGST reduces a complex Hermitian-definite banded generalized
!&gt; eigenproblem  A*x = lambda*B*x  to standard form  C*y = lambda*y,
!&gt; such that C has the same bandwidth as A.
!&gt;
!&gt; B must have been previously factorized as S**H*S by CPBSTF, using a
!&gt; split Cholesky factorization. A is overwritten by C = X**H*A*X, where
!&gt; X = S**(-1)*Q and Q is a unitary matrix chosen to preserve the
!&gt; bandwidth of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form the transformation matrix X;
!&gt;          = 'V':  form X.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the transformed matrix X**H*A*X, stored in the same
!&gt;          format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is COMPLEX array, dimension (LDBB,N)
!&gt;          The banded factor S from the split Cholesky factorization of
!&gt;          B, as returned by CPBSTF, stored in the first kb+1 rows of
!&gt;          the array.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,N)
!&gt;          If VECT = 'V', the n-by-n matrix X.
!&gt;          If VECT = 'N', the array X is not referenced.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.
!&gt;          LDX &gt;= max(1,N) if VECT = 'V'; LDX &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsbgst (character vect, character uplo, integer n, integer ka, integer kb, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldbb, * ) bb, integer ldbb, double precision, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSBGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBGST reduces a real symmetric-definite banded generalized
!&gt; eigenproblem  A*x = lambda*B*x  to standard form  C*y = lambda*y,
!&gt; such that C has the same bandwidth as A.
!&gt;
!&gt; B must have been previously factorized as S**T*S by DPBSTF, using a
!&gt; split Cholesky factorization. A is overwritten by C = X**T*A*X, where
!&gt; X = S**(-1)*Q and Q is an orthogonal matrix chosen to preserve the
!&gt; bandwidth of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form the transformation matrix X;
!&gt;          = 'V':  form X.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the transformed matrix X**T*A*X, stored in the same
!&gt;          format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is DOUBLE PRECISION array, dimension (LDBB,N)
!&gt;          The banded factor S from the split Cholesky factorization of
!&gt;          B, as returned by DPBSTF, stored in the first KB+1 rows of
!&gt;          the array.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,N)
!&gt;          If VECT = 'V', the n-by-n matrix X.
!&gt;          If VECT = 'N', the array X is not referenced.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.
!&gt;          LDX &gt;= max(1,N) if VECT = 'V'; LDX &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssbgst (character vect, character uplo, integer n, integer ka, integer kb, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldbb, * ) bb, integer ldbb, real, dimension( ldx, * ) x, integer ldx, real, dimension( * ) work, integer info)</h3>
<p><b>SSBGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBGST reduces a real symmetric-definite banded generalized
!&gt; eigenproblem  A*x = lambda*B*x  to standard form  C*y = lambda*y,
!&gt; such that C has the same bandwidth as A.
!&gt;
!&gt; B must have been previously factorized as S**T*S by SPBSTF, using a
!&gt; split Cholesky factorization. A is overwritten by C = X**T*A*X, where
!&gt; X = S**(-1)*Q and Q is an orthogonal matrix chosen to preserve the
!&gt; bandwidth of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form the transformation matrix X;
!&gt;          = 'V':  form X.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the transformed matrix X**T*A*X, stored in the same
!&gt;          format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is REAL array, dimension (LDBB,N)
!&gt;          The banded factor S from the split Cholesky factorization of
!&gt;          B, as returned by SPBSTF, stored in the first KB+1 rows of
!&gt;          the array.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,N)
!&gt;          If VECT = 'V', the n-by-n matrix X.
!&gt;          If VECT = 'N', the array X is not referenced.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.
!&gt;          LDX &gt;= max(1,N) if VECT = 'V'; LDX &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhbgst (character vect, character uplo, integer n, integer ka, integer kb, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldbb, * ) bb, integer ldbb, complex*16, dimension( ldx, * ) x, integer ldx, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHBGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBGST reduces a complex Hermitian-definite banded generalized
!&gt; eigenproblem  A*x = lambda*B*x  to standard form  C*y = lambda*y,
!&gt; such that C has the same bandwidth as A.
!&gt;
!&gt; B must have been previously factorized as S**H*S by ZPBSTF, using a
!&gt; split Cholesky factorization. A is overwritten by C = X**H*A*X, where
!&gt; X = S**(-1)*Q and Q is a unitary matrix chosen to preserve the
!&gt; bandwidth of A.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>VECT</i></p>
<pre>!&gt;          VECT is CHARACTER*1
!&gt;          = 'N':  do not form the transformation matrix X;
!&gt;          = 'V':  form X.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>KA</i></p>

<pre>!&gt;          KA is INTEGER
!&gt;          The number of superdiagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= 0.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of superdiagonals of the matrix B if UPLO = 'U',
!&gt;          or the number of subdiagonals if UPLO = 'L'.  KA &gt;= KB &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first ka+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(ka+1+i-j,j) = A(i,j) for max(1,j-ka)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+ka).
!&gt;
!&gt;          On exit, the transformed matrix X**H*A*X, stored in the same
!&gt;          format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KA+1.
!&gt; </pre>
<p><i>BB</i></p>

<pre>!&gt;          BB is COMPLEX*16 array, dimension (LDBB,N)
!&gt;          The banded factor S from the split Cholesky factorization of
!&gt;          B, as returned by ZPBSTF, stored in the first kb+1 rows of
!&gt;          the array.
!&gt; </pre>
<p><i>LDBB</i></p>

<pre>!&gt;          LDBB is INTEGER
!&gt;          The leading dimension of the array BB.  LDBB &gt;= KB+1.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,N)
!&gt;          If VECT = 'V', the n-by-n matrix X.
!&gt;          If VECT = 'N', the array X is not referenced.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.
!&gt;          LDX &gt;= max(1,N) if VECT = 'V'; LDX &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
