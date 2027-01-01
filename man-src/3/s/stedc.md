---
title: "stedc(3)"
name: "stedc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stedc/"
description: "stedc – stedc: eig, divide and conquer"
---

<p>stedc – stedc: eig, divide and conquer</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cstedc (compz, n, d, e, z, ldz, work, lwork, rwork, lrwork, iwork, liwork, info) CSTEDC subroutine dstedc (compz, n, d, e, z, ldz, work, lwork, iwork, liwork, info) DSTEDC subroutine sstedc (compz, n, d, e, z, ldz, work, lwork, iwork, liwork, info) SSTEDC subroutine zstedc (compz, n, d, e, z, ldz, work, lwork, rwork, lrwork, iwork, liwork, info) ZSTEDC</p> <h2>Function Documentation</h2> <h3>subroutine cstedc (character compz, integer n, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>CSTEDC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSTEDC computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the divide and conquer method.
!&gt; The eigenvectors of a full or band complex Hermitian matrix can also
!&gt; be found if CHETRD or CHPTRD or CHBTRD has been used to reduce this
!&gt; matrix to tridiagonal form.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt;          = 'V':  Compute eigenvectors of original Hermitian matrix
!&gt;                  also.  On entry, Z contains the unitary matrix used
!&gt;                  to reduce the original matrix to tridiagonal form.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the subdiagonal elements of the tridiagonal matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,N)
!&gt;          On entry, if COMPZ = 'V', then Z contains the unitary
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original Hermitian matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If eigenvectors are desired, then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If COMPZ = 'N' or 'I', or N &lt;= 1, LWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1, LWORK must be at least N*N.
!&gt;          Note that for COMPZ = 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LWORK need
!&gt;          only be 1.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1, LRWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1, LRWORK must be at least
!&gt;                         1 + 3*N + 2*N*lg N + 4*N**2 ,
!&gt;                         where lg( N ) = smallest integer k such
!&gt;                         that 2**k &gt;= N.
!&gt;          If COMPZ = 'I' and N &gt; 1, LRWORK must be at least
!&gt;                         1 + 4*N + 2*N**2 .
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LRWORK
!&gt;          need only be max(1,2*(N-1)).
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
!&gt;          The dimension of the array IWORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1, LIWORK must be at least 1.
!&gt;          If COMPZ = 'V' or N &gt; 1,  LIWORK must be at least
!&gt;                                    6 + 6*N + 5*N*lg N.
!&gt;          If COMPZ = 'I' or N &gt; 1,  LIWORK must be at least
!&gt;                                    3 + 5*N .
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LIWORK
!&gt;          need only be 1.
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
!&gt;          &gt; 0:  The algorithm failed to compute an eigenvalue while
!&gt;                working on the submatrix lying in rows and columns
!&gt;                INFO/(N+1) through mod(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine dstedc (character compz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DSTEDC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEDC computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the divide and conquer method.
!&gt; The eigenvectors of a full or band real symmetric matrix can also be
!&gt; found if DSYTRD or DSPTRD or DSBTRD has been used to reduce this
!&gt; matrix to tridiagonal form.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt;          = 'V':  Compute eigenvectors of original dense symmetric
!&gt;                  matrix also.  On entry, Z contains the orthogonal
!&gt;                  matrix used to reduce the original matrix to
!&gt;                  tridiagonal form.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the subdiagonal elements of the tridiagonal matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,N)
!&gt;          On entry, if COMPZ = 'V', then Z contains the orthogonal
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original symmetric matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If eigenvectors are desired, then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1 then LWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1 then LWORK must be at least
!&gt;                         ( 1 + 3*N + 2*N*lg N + 4*N**2 ),
!&gt;                         where lg( N ) = smallest integer k such
!&gt;                         that 2**k &gt;= N.
!&gt;          If COMPZ = 'I' and N &gt; 1 then LWORK must be at least
!&gt;                         ( 1 + 4*N + N**2 ).
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LWORK need
!&gt;          only be max(1,2*(N-1)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1 then LIWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1 then LIWORK must be at least
!&gt;                         ( 6 + 6*N + 5*N*lg N ).
!&gt;          If COMPZ = 'I' and N &gt; 1 then LIWORK must be at least
!&gt;                         ( 3 + 5*N ).
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LIWORK
!&gt;          need only be 1.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  The algorithm failed to compute an eigenvalue while
!&gt;                working on the submatrix lying in rows and columns
!&gt;                INFO/(N+1) through mod(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h3>subroutine sstedc (character compz, integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>SSTEDC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEDC computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the divide and conquer method.
!&gt; The eigenvectors of a full or band real symmetric matrix can also be
!&gt; found if SSYTRD or SSPTRD or SSBTRD has been used to reduce this
!&gt; matrix to tridiagonal form.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt;          = 'V':  Compute eigenvectors of original dense symmetric
!&gt;                  matrix also.  On entry, Z contains the orthogonal
!&gt;                  matrix used to reduce the original matrix to
!&gt;                  tridiagonal form.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the subdiagonal elements of the tridiagonal matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,N)
!&gt;          On entry, if COMPZ = 'V', then Z contains the orthogonal
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original symmetric matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If eigenvectors are desired, then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1 then LWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1 then LWORK must be at least
!&gt;                         ( 1 + 3*N + 2*N*lg N + 4*N**2 ),
!&gt;                         where lg( N ) = smallest integer k such
!&gt;                         that 2**k &gt;= N.
!&gt;          If COMPZ = 'I' and N &gt; 1 then LWORK must be at least
!&gt;                         ( 1 + 4*N + N**2 ).
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LWORK need
!&gt;          only be max(1,2*(N-1)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1 then LIWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1 then LIWORK must be at least
!&gt;                         ( 6 + 6*N + 5*N*lg N ).
!&gt;          If COMPZ = 'I' and N &gt; 1 then LIWORK must be at least
!&gt;                         ( 3 + 5*N ).
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LIWORK
!&gt;          need only be 1.
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  The algorithm failed to compute an eigenvalue while
!&gt;                working on the submatrix lying in rows and columns
!&gt;                INFO/(N+1) through mod(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h3>subroutine zstedc (character compz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>ZSTEDC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSTEDC computes all eigenvalues and, optionally, eigenvectors of a
!&gt; symmetric tridiagonal matrix using the divide and conquer method.
!&gt; The eigenvectors of a full or band complex Hermitian matrix can also
!&gt; be found if ZHETRD or ZHPTRD or ZHBTRD has been used to reduce this
!&gt; matrix to tridiagonal form.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPZ</i></p>
<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N':  Compute eigenvalues only.
!&gt;          = 'I':  Compute eigenvectors of tridiagonal matrix also.
!&gt;          = 'V':  Compute eigenvectors of original Hermitian matrix
!&gt;                  also.  On entry, Z contains the unitary matrix used
!&gt;                  to reduce the original matrix to tridiagonal form.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the diagonal elements of the tridiagonal matrix.
!&gt;          On exit, if INFO = 0, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the subdiagonal elements of the tridiagonal matrix.
!&gt;          On exit, E has been destroyed.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,N)
!&gt;          On entry, if COMPZ = 'V', then Z contains the unitary
!&gt;          matrix used in the reduction to tridiagonal form.
!&gt;          On exit, if INFO = 0, then if COMPZ = 'V', Z contains the
!&gt;          orthonormal eigenvectors of the original Hermitian matrix,
!&gt;          and if COMPZ = 'I', Z contains the orthonormal eigenvectors
!&gt;          of the symmetric tridiagonal matrix.
!&gt;          If  COMPZ = 'N', then Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1.
!&gt;          If eigenvectors are desired, then LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If COMPZ = 'N' or 'I', or N &lt;= 1, LWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1, LWORK must be at least N*N.
!&gt;          Note that for COMPZ = 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LWORK need
!&gt;          only be 1.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal sizes of the WORK, RWORK and
!&gt;          IWORK arrays, returns these values as the first entries of
!&gt;          the WORK, RWORK and IWORK arrays, and no error message
!&gt;          related to LWORK or LRWORK or LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1, LRWORK must be at least 1.
!&gt;          If COMPZ = 'V' and N &gt; 1, LRWORK must be at least
!&gt;                         1 + 3*N + 2*N*lg N + 4*N**2 ,
!&gt;                         where lg( N ) = smallest integer k such
!&gt;                         that 2**k &gt;= N.
!&gt;          If COMPZ = 'I' and N &gt; 1, LRWORK must be at least
!&gt;                         1 + 4*N + 2*N**2 .
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LRWORK
!&gt;          need only be max(1,2*(N-1)).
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
!&gt;          The dimension of the array IWORK.
!&gt;          If COMPZ = 'N' or N &lt;= 1, LIWORK must be at least 1.
!&gt;          If COMPZ = 'V' or N &gt; 1,  LIWORK must be at least
!&gt;                                    6 + 6*N + 5*N*lg N.
!&gt;          If COMPZ = 'I' or N &gt; 1,  LIWORK must be at least
!&gt;                                    3 + 5*N .
!&gt;          Note that for COMPZ = 'I' or 'V', then if N is less than or
!&gt;          equal to the minimum divide size, usually 25, then LIWORK
!&gt;          need only be 1.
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
!&gt;          &gt; 0:  The algorithm failed to compute an eigenvalue while
!&gt;                working on the submatrix lying in rows and columns
!&gt;                INFO/(N+1) through mod(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
