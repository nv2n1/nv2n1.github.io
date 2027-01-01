---
title: "hbevd(3)"
name: "hbevd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbevd/"
description: "hbevd – {hb,sb}evd: eig, divide and conquer"
---

<p>hbevd – {hb,sb}evd: eig, divide and conquer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbevd (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, rwork, lrwork, iwork, liwork, info) CHBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine dsbevd (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, iwork, liwork, info) DSBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine ssbevd (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, iwork, liwork, info) SSBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices subroutine zhbevd (jobz, uplo, n, kd, ab, ldab, w, z, ldz, work, lwork, rwork, lrwork, iwork, liwork, info) ZHBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine chbevd (character jobz, character uplo, integer n, integer kd, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) w, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> CHBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBEVD computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a complex Hermitian band matrix A.  If eigenvectors are desired, it
!&gt; uses a divide and conquer algorithm.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK must be at least 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be at least N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be at least 2*N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array,
!&gt;                                         dimension (LRWORK)
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of array RWORK.
!&gt;          If N &lt;= 1,               LRWORK must be at least 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LRWORK must be at least N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LRWORK must be at least
!&gt;                        1 + 5*N + 2*N**2.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of array IWORK.
!&gt;          If JOBZ = 'N' or N &lt;= 1, LIWORK must be at least 1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LIWORK must be at least 3 + 5*N .
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsbevd (character jobz, character uplo, integer n, integer kd, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) w, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> DSBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBEVD computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a real symmetric band matrix A. If eigenvectors are desired, it uses
!&gt; a divide and conquer algorithm.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array,
!&gt;                                         dimension (LWORK)
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          IF N &lt;= 1,                LWORK must be at least 1.
!&gt;          If JOBZ  = 'N' and N &gt; 2, LWORK must be at least 2*N.
!&gt;          If JOBZ  = 'V' and N &gt; 2, LWORK must be at least
!&gt;                         ( 1 + 5*N + 2*N**2 ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If JOBZ  = 'N' or N &lt;= 1, LIWORK must be at least 1.
!&gt;          If JOBZ  = 'V' and N &gt; 2, LIWORK must be at least 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssbevd (character jobz, character uplo, integer n, integer kd, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) w, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> SSBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBEVD computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a real symmetric band matrix A. If eigenvectors are desired, it uses
!&gt; a divide and conquer algorithm.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          AB is REAL array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the symmetric band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array,
!&gt;                                         dimension (LWORK)
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          IF N &lt;= 1,                LWORK must be at least 1.
!&gt;          If JOBZ  = 'N' and N &gt; 2, LWORK must be at least 2*N.
!&gt;          If JOBZ  = 'V' and N &gt; 2, LWORK must be at least
!&gt;                         ( 1 + 5*N + 2*N**2 ).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK and IWORK
!&gt;          arrays, returns these values as the first entries of the WORK
!&gt;          and IWORK arrays, and no error message related to LWORK or
!&gt;          LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If JOBZ  = 'N' or N &lt;= 1, LIWORK must be at least 1.
!&gt;          If JOBZ  = 'V' and N &gt; 2, LIWORK must be at least 3 + 5*N.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK and IWORK arrays, and no error message related to
!&gt;          LWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhbevd (character jobz, character uplo, integer n, integer kd, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) w, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b> ZHBEVD computes the eigenvalues and, optionally, the left and/or right eigenvectors for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBEVD computes all the eigenvalues and, optionally, eigenvectors of
!&gt; a complex Hermitian band matrix A.  If eigenvectors are desired, it
!&gt; uses a divide and conquer algorithm.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBZ</i></p>
<pre>!&gt;          JOBZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only;
!&gt;          = 'V':  Compute eigenvalues and eigenvectors.
!&gt; </pre>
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

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB, N)
!&gt;          On entry, the upper or lower triangle of the Hermitian band
!&gt;          matrix A, stored in the first KD+1 rows of the array.  The
!&gt;          j-th column of A is stored in the j-th column of the array AB
!&gt;          as follows:
!&gt;          if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AB(1+i-j,j)    = A(i,j) for j&lt;=i&lt;=min(n,j+kd).
!&gt;
!&gt;          On exit, AB is overwritten by values generated during the
!&gt;          reduction to tridiagonal form.  If UPLO = 'U', the first
!&gt;          superdiagonal and the diagonal of the tridiagonal matrix T
!&gt;          are returned in rows KD and KD+1 of AB, and if UPLO = 'L',
!&gt;          the diagonal and first subdiagonal of T are returned in the
!&gt;          first two rows of AB.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= KD + 1.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          If JOBZ = 'V', then if INFO = 0, Z contains the orthonormal
!&gt;          eigenvectors of the matrix A, with the i-th column of Z
!&gt;          holding the eigenvector associated with W(i).
!&gt;          If JOBZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If N &lt;= 1,               LWORK must be at least 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LWORK must be at least N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LWORK must be at least 2*N**2.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array,
!&gt;                                         dimension (LRWORK)
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of array RWORK.
!&gt;          If N &lt;= 1,               LRWORK must be at least 1.
!&gt;          If JOBZ = 'N' and N &gt; 1, LRWORK must be at least N.
!&gt;          If JOBZ = 'V' and N &gt; 1, LRWORK must be at least
!&gt;                        1 + 5*N + 2*N**2.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of array IWORK.
!&gt;          If JOBZ = 'N' or N &lt;= 1, LIWORK must be at least 1.
!&gt;          If JOBZ = 'V' and N &gt; 1, LIWORK must be at least 3 + 5*N .
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal sizes of the WORK, RWORK
!&gt;          and IWORK arrays, returns these values as the first entries
!&gt;          of the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the algorithm failed to converge; i
!&gt;                off-diagonal elements of an intermediate tridiagonal
!&gt;                form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
