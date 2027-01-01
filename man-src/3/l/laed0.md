---
title: "laed0(3)"
name: "laed0"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed0/"
description: "laed0 – laed0: D&C step: top level solver"
---

<p>laed0 – laed0: D&amp;C step: top level solver</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claed0 (qsiz, n, d, e, q, ldq, qstore, ldqs, rwork, iwork, info) CLAED0 used by CSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method. subroutine dlaed0 (icompq, qsiz, n, d, e, q, ldq, qstore, ldqs, work, iwork, info) DLAED0 used by DSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method. subroutine slaed0 (icompq, qsiz, n, d, e, q, ldq, qstore, ldqs, work, iwork, info) SLAED0 used by SSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method. subroutine zlaed0 (qsiz, n, d, e, q, ldq, qstore, ldqs, rwork, iwork, info) ZLAED0 used by ZSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method.</p> <h2>Function Documentation</h2> <h3>subroutine claed0 (integer qsiz, integer n, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldqs, * ) qstore, integer ldqs, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CLAED0</b> used by CSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Using the divide and conquer method, CLAED0 computes all eigenvalues
!&gt; of a symmetric tridiagonal matrix which is one diagonal block of
!&gt; those from reducing a dense or band Hermitian matrix and
!&gt; corresponding eigenvectors of the dense or band matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>QSIZ</i></p>
<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the unitary matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, the diagonal elements of the tridiagonal matrix.
!&gt;         On exit, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;         On entry, the off-diagonal elements of the tridiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;         On entry, Q must contain an QSIZ x N matrix whose columns
!&gt;         unitarily orthonormal. It is a part of the unitary matrix
!&gt;         that reduces the full dense Hermitian matrix to a
!&gt;         (reducible) symmetric tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array,
!&gt;         the dimension of IWORK must be at least
!&gt;                      6 + 6*N + 5*N*lg N
!&gt;                      ( lg( N ) = smallest integer k
!&gt;                                  such that 2^k &gt;= N )
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array,
!&gt;                               dimension (1 + 3*N + 2*N*lg N + 3*N**2)
!&gt;                        ( lg( N ) = smallest integer k
!&gt;                                    such that 2^k &gt;= N )
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is COMPLEX array, dimension (LDQS, N)
!&gt;         Used to store parts of
!&gt;         the eigenvector matrix when the updating matrix multiplies
!&gt;         take place.
!&gt; </pre>
<p><i>LDQS</i></p>

<pre>!&gt;          LDQS is INTEGER
!&gt;         The leading dimension of the array QSTORE.
!&gt;         LDQS &gt;= max(1,N).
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

<p>NAG Ltd.</p> <h3>subroutine dlaed0 (integer icompq, integer qsiz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldqs, * ) qstore, integer ldqs, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLAED0</b> used by DSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED0 computes all eigenvalues and corresponding eigenvectors of a
!&gt; symmetric tridiagonal matrix using the divide and conquer method.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          = 0:  Compute eigenvalues only.
!&gt;          = 1:  Compute eigenvectors of original dense symmetric matrix
!&gt;                also.  On entry, Q contains the orthogonal matrix used
!&gt;                to reduce the original matrix to tridiagonal form.
!&gt;          = 2:  Compute eigenvalues and eigenvectors of tridiagonal
!&gt;                matrix.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the orthogonal matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, the main diagonal of the tridiagonal matrix.
!&gt;         On exit, its eigenvalues.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;         The off-diagonal elements of the tridiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;         On entry, Q must contain an N-by-N orthogonal matrix.
!&gt;         If ICOMPQ = 0    Q is not referenced.
!&gt;         If ICOMPQ = 1    On entry, Q is a subset of the columns of the
!&gt;                          orthogonal matrix used to reduce the full
!&gt;                          matrix to tridiagonal form corresponding to
!&gt;                          the subset of the full matrix which is being
!&gt;                          decomposed at this time.
!&gt;         If ICOMPQ = 2    On entry, Q will be the identity matrix.
!&gt;                          On exit, Q contains the eigenvectors of the
!&gt;                          tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  If eigenvectors are
!&gt;         desired, then  LDQ &gt;= max(1,N).  In any case,  LDQ &gt;= 1.
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is DOUBLE PRECISION array, dimension (LDQS, N)
!&gt;         Referenced only when ICOMPQ = 1.  Used to store parts of
!&gt;         the eigenvector matrix when the updating matrix multiplies
!&gt;         take place.
!&gt; </pre>
<p><i>LDQS</i></p>

<pre>!&gt;          LDQS is INTEGER
!&gt;         The leading dimension of the array QSTORE.  If ICOMPQ = 1,
!&gt;         then  LDQS &gt;= max(1,N).  In any case,  LDQS &gt;= 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array,
!&gt;         If ICOMPQ = 0 or 1, the dimension of WORK must be at least
!&gt;                     1 + 3*N + 2*N*lg N + 3*N**2
!&gt;                     ( lg( N ) = smallest integer k
!&gt;                                 such that 2^k &gt;= N )
!&gt;         If ICOMPQ = 2, the dimension of WORK must be at least
!&gt;                     4*N + N**2.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array,
!&gt;         If ICOMPQ = 0 or 1, the dimension of IWORK must be at least
!&gt;                        6 + 6*N + 5*N*lg N.
!&gt;                        ( lg( N ) = smallest integer k
!&gt;                                    such that 2^k &gt;= N )
!&gt;         If ICOMPQ = 2, the dimension of IWORK must be at least
!&gt;                        3 + 5*N.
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaed0 (integer icompq, integer qsiz, integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldqs, * ) qstore, integer ldqs, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLAED0</b> used by SSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED0 computes all eigenvalues and corresponding eigenvectors of a
!&gt; symmetric tridiagonal matrix using the divide and conquer method.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          = 0:  Compute eigenvalues only.
!&gt;          = 1:  Compute eigenvectors of original dense symmetric matrix
!&gt;                also.  On entry, Q contains the orthogonal matrix used
!&gt;                to reduce the original matrix to tridiagonal form.
!&gt;          = 2:  Compute eigenvalues and eigenvectors of tridiagonal
!&gt;                matrix.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the orthogonal matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, the main diagonal of the tridiagonal matrix.
!&gt;         On exit, its eigenvalues.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;         The off-diagonal elements of the tridiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;         On entry, Q must contain an N-by-N orthogonal matrix.
!&gt;         If ICOMPQ = 0    Q is not referenced.
!&gt;         If ICOMPQ = 1    On entry, Q is a subset of the columns of the
!&gt;                          orthogonal matrix used to reduce the full
!&gt;                          matrix to tridiagonal form corresponding to
!&gt;                          the subset of the full matrix which is being
!&gt;                          decomposed at this time.
!&gt;         If ICOMPQ = 2    On entry, Q will be the identity matrix.
!&gt;                          On exit, Q contains the eigenvectors of the
!&gt;                          tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  If eigenvectors are
!&gt;         desired, then  LDQ &gt;= max(1,N).  In any case,  LDQ &gt;= 1.
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is REAL array, dimension (LDQS, N)
!&gt;         Referenced only when ICOMPQ = 1.  Used to store parts of
!&gt;         the eigenvector matrix when the updating matrix multiplies
!&gt;         take place.
!&gt; </pre>
<p><i>LDQS</i></p>

<pre>!&gt;          LDQS is INTEGER
!&gt;         The leading dimension of the array QSTORE.  If ICOMPQ = 1,
!&gt;         then  LDQS &gt;= max(1,N).  In any case,  LDQS &gt;= 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array,
!&gt;         If ICOMPQ = 0 or 1, the dimension of WORK must be at least
!&gt;                     1 + 3*N + 2*N*lg N + 3*N**2
!&gt;                     ( lg( N ) = smallest integer k
!&gt;                                 such that 2^k &gt;= N )
!&gt;         If ICOMPQ = 2, the dimension of WORK must be at least
!&gt;                     4*N + N**2.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array,
!&gt;         If ICOMPQ = 0 or 1, the dimension of IWORK must be at least
!&gt;                        6 + 6*N + 5*N*lg N.
!&gt;                        ( lg( N ) = smallest integer k
!&gt;                                    such that 2^k &gt;= N )
!&gt;         If ICOMPQ = 2, the dimension of IWORK must be at least
!&gt;                        3 + 5*N.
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine zlaed0 (integer qsiz, integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldqs, * ) qstore, integer ldqs, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZLAED0</b> used by ZSTEDC. Computes all eigenvalues and corresponding eigenvectors of an unreduced symmetric tridiagonal matrix using the divide and conquer method.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Using the divide and conquer method, ZLAED0 computes all eigenvalues
!&gt; of a symmetric tridiagonal matrix which is one diagonal block of
!&gt; those from reducing a dense or band Hermitian matrix and
!&gt; corresponding eigenvectors of the dense or band matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>QSIZ</i></p>
<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the unitary matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, the diagonal elements of the tridiagonal matrix.
!&gt;         On exit, the eigenvalues in ascending order.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;         On entry, the off-diagonal elements of the tridiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;         On entry, Q must contain an QSIZ x N matrix whose columns
!&gt;         unitarily orthonormal. It is a part of the unitary matrix
!&gt;         that reduces the full dense Hermitian matrix to a
!&gt;         (reducible) symmetric tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array,
!&gt;         the dimension of IWORK must be at least
!&gt;                      6 + 6*N + 5*N*lg N
!&gt;                      ( lg( N ) = smallest integer k
!&gt;                                  such that 2^k &gt;= N )
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array,
!&gt;                               dimension (1 + 3*N + 2*N*lg N + 3*N**2)
!&gt;                        ( lg( N ) = smallest integer k
!&gt;                                    such that 2^k &gt;= N )
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is COMPLEX*16 array, dimension (LDQS, N)
!&gt;         Used to store parts of
!&gt;         the eigenvector matrix when the updating matrix multiplies
!&gt;         take place.
!&gt; </pre>
<p><i>LDQS</i></p>

<pre>!&gt;          LDQS is INTEGER
!&gt;         The leading dimension of the array QSTORE.
!&gt;         LDQS &gt;= max(1,N).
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
