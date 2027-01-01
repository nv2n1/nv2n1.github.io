---
title: "laqhb(3)"
name: "laqhb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqhb/"
description: "laqhb – laqhb: row/col scale matrix"
---

<p>laqhb – laqhb: row/col scale matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqhb (uplo, n, kd, ab, ldab, s, scond, amax, equed) CLAQHB scales a Hermitian band matrix, using scaling factors computed by cpbequ. subroutine claqsb (uplo, n, kd, ab, ldab, s, scond, amax, equed) CLAQSB scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ. subroutine dlaqsb (uplo, n, kd, ab, ldab, s, scond, amax, equed) DLAQSB scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ. subroutine slaqsb (uplo, n, kd, ab, ldab, s, scond, amax, equed) SLAQSB scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ. subroutine zlaqhb (uplo, n, kd, ab, ldab, s, scond, amax, equed) ZLAQHB scales a Hermitian band matrix, using scaling factors computed by cpbequ. subroutine zlaqsb (uplo, n, kd, ab, ldab, s, scond, amax, equed) ZLAQSB scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ.</p> <h2>Function Documentation</h2> <h3>subroutine claqhb (character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>CLAQHB</b> scales a Hermitian band matrix, using scaling factors computed by cpbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQHB equilibrates an Hermitian band matrix A using the scaling
!&gt; factors in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine claqsb (character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>CLAQSB</b> scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQSB equilibrates a symmetric band matrix A using the scaling
!&gt; factors in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaqsb (character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>DLAQSB</b> scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQSB equilibrates a symmetric band matrix A using the scaling
!&gt; factors in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaqsb (character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>SLAQSB</b> scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQSB equilibrates a symmetric band matrix A using the scaling
!&gt; factors in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**T*U or A = L*L**T of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaqhb (character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>ZLAQHB</b> scales a Hermitian band matrix, using scaling factors computed by cpbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQHB equilibrates a Hermitian band matrix A
!&gt; using the scaling factors in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaqsb (character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>ZLAQSB</b> scales a symmetric/Hermitian band matrix, using scaling factors computed by spbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQSB equilibrates a symmetric band matrix A using the scaling
!&gt; factors in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KD</i></p>

<pre>!&gt;          KD is INTEGER
!&gt;          The number of super-diagonals of the matrix A if UPLO = 'U',
!&gt;          or the number of sub-diagonals if UPLO = 'L'.  KD &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, if INFO = 0, the triangular factor U or L from the
!&gt;          Cholesky factorization A = U**H *U or A = L*L**H of the band
!&gt;          matrix A, in the same storage format as A.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD+1.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
