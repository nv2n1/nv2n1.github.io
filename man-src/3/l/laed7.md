---
title: "laed7(3)"
name: "laed7"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed7/"
description: "laed7 – laed7: D&C step: merge subproblems"
---

<p>laed7 – laed7: D&amp;C step: merge subproblems</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claed7 (n, cutpnt, qsiz, tlvls, curlvl, curpbm, d, q, ldq, rho, indxq, qstore, qptr, prmptr, perm, givptr, givcol, givnum, work, rwork, iwork, info) CLAED7 used by CSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense. subroutine dlaed7 (icompq, n, qsiz, tlvls, curlvl, curpbm, d, q, ldq, indxq, rho, cutpnt, qstore, qptr, prmptr, perm, givptr, givcol, givnum, work, iwork, info) DLAED7 used by DSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense. subroutine slaed7 (icompq, n, qsiz, tlvls, curlvl, curpbm, d, q, ldq, indxq, rho, cutpnt, qstore, qptr, prmptr, perm, givptr, givcol, givnum, work, iwork, info) SLAED7 used by SSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense. subroutine zlaed7 (n, cutpnt, qsiz, tlvls, curlvl, curpbm, d, q, ldq, rho, indxq, qstore, qptr, prmptr, perm, givptr, givcol, givnum, work, rwork, iwork, info) ZLAED7 used by ZSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense.</p> <h2>Function Documentation</h2> <h3>subroutine claed7 (integer n, integer cutpnt, integer qsiz, integer tlvls, integer curlvl, integer curpbm, real, dimension( * ) d, complex, dimension( ldq, * ) q, integer ldq, real rho, integer, dimension( * ) indxq, real, dimension( * ) qstore, integer, dimension( * ) qptr, integer, dimension( * ) prmptr, integer, dimension( * ) perm, integer, dimension( * ) givptr, integer, dimension( 2, * ) givcol, real, dimension( 2, * ) givnum, complex, dimension( * ) work, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CLAED7</b> used by CSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAED7 computes the updated eigensystem of a diagonal
!&gt; matrix after modification by a rank-one symmetric matrix. This
!&gt; routine is used only for the eigenproblem which requires all
!&gt; eigenvalues and optionally eigenvectors of a dense or banded
!&gt; Hermitian matrix that has been reduced to tridiagonal form.
!&gt;
!&gt;   T = Q(in) ( D(in) + RHO * Z*Z**H ) Q**H(in) = Q(out) * D(out) * Q**H(out)
!&gt;
!&gt;   where Z = Q**Hu, u is a vector of length N with ones in the
!&gt;   CUTPNT and CUTPNT + 1 th elements and zeros elsewhere.
!&gt;
!&gt;    The eigenvectors of the original matrix are stored in Q, and the
!&gt;    eigenvalues are in D.  The algorithm consists of three stages:
!&gt;
!&gt;       The first stage consists of deflating the size of the problem
!&gt;       when there are multiple eigenvalues or if there is a zero in
!&gt;       the Z vector.  For each such occurrence the dimension of the
!&gt;       secular equation problem is reduced by one.  This stage is
!&gt;       performed by the routine SLAED2.
!&gt;
!&gt;       The second stage consists of calculating the updated
!&gt;       eigenvalues. This is done by finding the roots of the secular
!&gt;       equation via the routine SLAED4 (as called by SLAED3).
!&gt;       This routine also calculates the eigenvectors of the current
!&gt;       problem.
!&gt;
!&gt;       The final stage consists of computing the updated eigenvectors
!&gt;       directly using the updated eigenvalues.  The eigenvectors for
!&gt;       the current problem are multiplied with the eigenvectors from
!&gt;       the overall problem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         Contains the location of the last eigenvalue in the leading
!&gt;         sub-matrix.  min(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the unitary matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N.
!&gt; </pre>
<p><i>TLVLS</i></p>

<pre>!&gt;          TLVLS is INTEGER
!&gt;         The total number of merging levels in the overall divide and
!&gt;         conquer tree.
!&gt; </pre>
<p><i>CURLVL</i></p>

<pre>!&gt;          CURLVL is INTEGER
!&gt;         The current level in the overall merge routine,
!&gt;         0 &lt;= curlvl &lt;= tlvls.
!&gt; </pre>
<p><i>CURPBM</i></p>

<pre>!&gt;          CURPBM is INTEGER
!&gt;         The current problem in the current level in the overall
!&gt;         merge routine (counting from upper left to lower right).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, the eigenvalues of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvalues of the repaired matrix.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;         On entry, the eigenvectors of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvectors of the repaired tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         Contains the subdiagonal element used to create the rank-1
!&gt;         modification.
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which will reintegrate the
!&gt;         subproblem just solved back into sorted order,
!&gt;         ie. D( INDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (4*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array,
!&gt;                                 dimension (3*N+2*QSIZ*N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (QSIZ*N)
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is REAL array, dimension (N**2+1)
!&gt;         Stores eigenvectors of submatrices encountered during
!&gt;         divide and conquer, packed together. QPTR points to
!&gt;         beginning of the submatrices.
!&gt; </pre>
<p><i>QPTR</i></p>

<pre>!&gt;          QPTR is INTEGER array, dimension (N+2)
!&gt;         List of indices pointing to beginning of submatrices stored
!&gt;         in QSTORE. The submatrices are numbered starting at the
!&gt;         bottom left of the divide and conquer tree, from left to
!&gt;         right and bottom to top.
!&gt; </pre>
<p><i>PRMPTR</i></p>

<pre>!&gt;          PRMPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in PERM a
!&gt;         level's permutation is stored.  PRMPTR(i+1) - PRMPTR(i)
!&gt;         indicates the size of the permutation and also the size of
!&gt;         the full, non-deflated problem.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N lg N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in GIVCOL a
!&gt;         level's Givens rotations are stored.  GIVPTR(i+1) - GIVPTR(i)
!&gt;         indicates the number of Givens rotations.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N lg N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension (2, N lg N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, an eigenvalue did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaed7 (integer icompq, integer n, integer qsiz, integer tlvls, integer curlvl, integer curpbm, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, double precision rho, integer cutpnt, double precision, dimension( * ) qstore, integer, dimension( * ) qptr, integer, dimension( * ) prmptr, integer, dimension( * ) perm, integer, dimension( * ) givptr, integer, dimension( 2, * ) givcol, double precision, dimension( 2, * ) givnum, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLAED7</b> used by DSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED7 computes the updated eigensystem of a diagonal
!&gt; matrix after modification by a rank-one symmetric matrix. This
!&gt; routine is used only for the eigenproblem which requires all
!&gt; eigenvalues and optionally eigenvectors of a dense symmetric matrix
!&gt; that has been reduced to tridiagonal form.  DLAED1 handles
!&gt; the case in which all eigenvalues and eigenvectors of a symmetric
!&gt; tridiagonal matrix are desired.
!&gt;
!&gt;   T = Q(in) ( D(in) + RHO * Z*Z**T ) Q**T(in) = Q(out) * D(out) * Q**T(out)
!&gt;
!&gt;    where Z = Q**Tu, u is a vector of length N with ones in the
!&gt;    CUTPNT and CUTPNT + 1 th elements and zeros elsewhere.
!&gt;
!&gt;    The eigenvectors of the original matrix are stored in Q, and the
!&gt;    eigenvalues are in D.  The algorithm consists of three stages:
!&gt;
!&gt;       The first stage consists of deflating the size of the problem
!&gt;       when there are multiple eigenvalues or if there is a zero in
!&gt;       the Z vector.  For each such occurrence the dimension of the
!&gt;       secular equation problem is reduced by one.  This stage is
!&gt;       performed by the routine DLAED8.
!&gt;
!&gt;       The second stage consists of calculating the updated
!&gt;       eigenvalues. This is done by finding the roots of the secular
!&gt;       equation via the routine DLAED4 (as called by DLAED9).
!&gt;       This routine also calculates the eigenvectors of the current
!&gt;       problem.
!&gt;
!&gt;       The final stage consists of computing the updated eigenvectors
!&gt;       directly using the updated eigenvalues.  The eigenvectors for
!&gt;       the current problem are multiplied with the eigenvectors from
!&gt;       the overall problem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          = 0:  Compute eigenvalues only.
!&gt;          = 1:  Compute eigenvectors of original dense symmetric matrix
!&gt;                also.  On entry, Q contains the orthogonal matrix used
!&gt;                to reduce the original matrix to tridiagonal form.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the orthogonal matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>TLVLS</i></p>

<pre>!&gt;          TLVLS is INTEGER
!&gt;         The total number of merging levels in the overall divide and
!&gt;         conquer tree.
!&gt; </pre>
<p><i>CURLVL</i></p>

<pre>!&gt;          CURLVL is INTEGER
!&gt;         The current level in the overall merge routine,
!&gt;         0 &lt;= CURLVL &lt;= TLVLS.
!&gt; </pre>
<p><i>CURPBM</i></p>

<pre>!&gt;          CURPBM is INTEGER
!&gt;         The current problem in the current level in the overall
!&gt;         merge routine (counting from upper left to lower right).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, the eigenvalues of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvalues of the repaired matrix.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;         On entry, the eigenvectors of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvectors of the repaired tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         The permutation which will reintegrate the subproblem just
!&gt;         solved back into sorted order, i.e., D( INDXQ( I = 1, N ) )
!&gt;         will be in ascending order.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         The subdiagonal element used to create the rank-1
!&gt;         modification.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         Contains the location of the last eigenvalue in the leading
!&gt;         sub-matrix.  min(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is DOUBLE PRECISION array, dimension (N**2+1)
!&gt;         Stores eigenvectors of submatrices encountered during
!&gt;         divide and conquer, packed together. QPTR points to
!&gt;         beginning of the submatrices.
!&gt; </pre>
<p><i>QPTR</i></p>

<pre>!&gt;          QPTR is INTEGER array, dimension (N+2)
!&gt;         List of indices pointing to beginning of submatrices stored
!&gt;         in QSTORE. The submatrices are numbered starting at the
!&gt;         bottom left of the divide and conquer tree, from left to
!&gt;         right and bottom to top.
!&gt; </pre>
<p><i>PRMPTR</i></p>

<pre>!&gt;          PRMPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in PERM a
!&gt;         level's permutation is stored.  PRMPTR(i+1) - PRMPTR(i)
!&gt;         indicates the size of the permutation and also the size of
!&gt;         the full, non-deflated problem.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N lg N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in GIVCOL a
!&gt;         level's Givens rotations are stored.  GIVPTR(i+1) - GIVPTR(i)
!&gt;         indicates the number of Givens rotations.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N lg N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension (2, N lg N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N+2*QSIZ*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, an eigenvalue did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaed7 (integer icompq, integer n, integer qsiz, integer tlvls, integer curlvl, integer curpbm, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, real rho, integer cutpnt, real, dimension( * ) qstore, integer, dimension( * ) qptr, integer, dimension( * ) prmptr, integer, dimension( * ) perm, integer, dimension( * ) givptr, integer, dimension( 2, * ) givcol, real, dimension( 2, * ) givnum, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLAED7</b> used by SSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED7 computes the updated eigensystem of a diagonal
!&gt; matrix after modification by a rank-one symmetric matrix. This
!&gt; routine is used only for the eigenproblem which requires all
!&gt; eigenvalues and optionally eigenvectors of a dense symmetric matrix
!&gt; that has been reduced to tridiagonal form.  SLAED1 handles
!&gt; the case in which all eigenvalues and eigenvectors of a symmetric
!&gt; tridiagonal matrix are desired.
!&gt;
!&gt;   T = Q(in) ( D(in) + RHO * Z*Z**T ) Q**T(in) = Q(out) * D(out) * Q**T(out)
!&gt;
!&gt;    where Z = Q**Tu, u is a vector of length N with ones in the
!&gt;    CUTPNT and CUTPNT + 1 th elements and zeros elsewhere.
!&gt;
!&gt;    The eigenvectors of the original matrix are stored in Q, and the
!&gt;    eigenvalues are in D.  The algorithm consists of three stages:
!&gt;
!&gt;       The first stage consists of deflating the size of the problem
!&gt;       when there are multiple eigenvalues or if there is a zero in
!&gt;       the Z vector.  For each such occurrence the dimension of the
!&gt;       secular equation problem is reduced by one.  This stage is
!&gt;       performed by the routine SLAED8.
!&gt;
!&gt;       The second stage consists of calculating the updated
!&gt;       eigenvalues. This is done by finding the roots of the secular
!&gt;       equation via the routine SLAED4 (as called by SLAED9).
!&gt;       This routine also calculates the eigenvectors of the current
!&gt;       problem.
!&gt;
!&gt;       The final stage consists of computing the updated eigenvectors
!&gt;       directly using the updated eigenvalues.  The eigenvectors for
!&gt;       the current problem are multiplied with the eigenvectors from
!&gt;       the overall problem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          = 0:  Compute eigenvalues only.
!&gt;          = 1:  Compute eigenvectors of original dense symmetric matrix
!&gt;                also.  On entry, Q contains the orthogonal matrix used
!&gt;                to reduce the original matrix to tridiagonal form.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the orthogonal matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>TLVLS</i></p>

<pre>!&gt;          TLVLS is INTEGER
!&gt;         The total number of merging levels in the overall divide and
!&gt;         conquer tree.
!&gt; </pre>
<p><i>CURLVL</i></p>

<pre>!&gt;          CURLVL is INTEGER
!&gt;         The current level in the overall merge routine,
!&gt;         0 &lt;= CURLVL &lt;= TLVLS.
!&gt; </pre>
<p><i>CURPBM</i></p>

<pre>!&gt;          CURPBM is INTEGER
!&gt;         The current problem in the current level in the overall
!&gt;         merge routine (counting from upper left to lower right).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, the eigenvalues of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvalues of the repaired matrix.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;         On entry, the eigenvectors of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvectors of the repaired tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         The permutation which will reintegrate the subproblem just
!&gt;         solved back into sorted order, i.e., D( INDXQ( I = 1, N ) )
!&gt;         will be in ascending order.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         The subdiagonal element used to create the rank-1
!&gt;         modification.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         Contains the location of the last eigenvalue in the leading
!&gt;         sub-matrix.  min(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is REAL array, dimension (N**2+1)
!&gt;         Stores eigenvectors of submatrices encountered during
!&gt;         divide and conquer, packed together. QPTR points to
!&gt;         beginning of the submatrices.
!&gt; </pre>
<p><i>QPTR</i></p>

<pre>!&gt;          QPTR is INTEGER array, dimension (N+2)
!&gt;         List of indices pointing to beginning of submatrices stored
!&gt;         in QSTORE. The submatrices are numbered starting at the
!&gt;         bottom left of the divide and conquer tree, from left to
!&gt;         right and bottom to top.
!&gt; </pre>
<p><i>PRMPTR</i></p>

<pre>!&gt;          PRMPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in PERM a
!&gt;         level's permutation is stored.  PRMPTR(i+1) - PRMPTR(i)
!&gt;         indicates the size of the permutation and also the size of
!&gt;         the full, non-deflated problem.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N lg N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in GIVCOL a
!&gt;         level's Givens rotations are stored.  GIVPTR(i+1) - GIVPTR(i)
!&gt;         indicates the number of Givens rotations.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N lg N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension (2, N lg N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (3*N+2*QSIZ*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (4*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, an eigenvalue did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine zlaed7 (integer n, integer cutpnt, integer qsiz, integer tlvls, integer curlvl, integer curpbm, double precision, dimension( * ) d, complex*16, dimension( ldq, * ) q, integer ldq, double precision rho, integer, dimension( * ) indxq, double precision, dimension( * ) qstore, integer, dimension( * ) qptr, integer, dimension( * ) prmptr, integer, dimension( * ) perm, integer, dimension( * ) givptr, integer, dimension( 2, * ) givcol, double precision, dimension( 2, * ) givnum, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZLAED7</b> used by ZSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAED7 computes the updated eigensystem of a diagonal
!&gt; matrix after modification by a rank-one symmetric matrix. This
!&gt; routine is used only for the eigenproblem which requires all
!&gt; eigenvalues and optionally eigenvectors of a dense or banded
!&gt; Hermitian matrix that has been reduced to tridiagonal form.
!&gt;
!&gt;   T = Q(in) ( D(in) + RHO * Z*Z**H ) Q**H(in) = Q(out) * D(out) * Q**H(out)
!&gt;
!&gt;   where Z = Q**Hu, u is a vector of length N with ones in the
!&gt;   CUTPNT and CUTPNT + 1 th elements and zeros elsewhere.
!&gt;
!&gt;    The eigenvectors of the original matrix are stored in Q, and the
!&gt;    eigenvalues are in D.  The algorithm consists of three stages:
!&gt;
!&gt;       The first stage consists of deflating the size of the problem
!&gt;       when there are multiple eigenvalues or if there is a zero in
!&gt;       the Z vector.  For each such occurrence the dimension of the
!&gt;       secular equation problem is reduced by one.  This stage is
!&gt;       performed by the routine DLAED2.
!&gt;
!&gt;       The second stage consists of calculating the updated
!&gt;       eigenvalues. This is done by finding the roots of the secular
!&gt;       equation via the routine DLAED4 (as called by SLAED3).
!&gt;       This routine also calculates the eigenvectors of the current
!&gt;       problem.
!&gt;
!&gt;       The final stage consists of computing the updated eigenvectors
!&gt;       directly using the updated eigenvalues.  The eigenvectors for
!&gt;       the current problem are multiplied with the eigenvectors from
!&gt;       the overall problem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         Contains the location of the last eigenvalue in the leading
!&gt;         sub-matrix.  min(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the unitary matrix used to reduce
!&gt;         the full matrix to tridiagonal form.  QSIZ &gt;= N.
!&gt; </pre>
<p><i>TLVLS</i></p>

<pre>!&gt;          TLVLS is INTEGER
!&gt;         The total number of merging levels in the overall divide and
!&gt;         conquer tree.
!&gt; </pre>
<p><i>CURLVL</i></p>

<pre>!&gt;          CURLVL is INTEGER
!&gt;         The current level in the overall merge routine,
!&gt;         0 &lt;= curlvl &lt;= tlvls.
!&gt; </pre>
<p><i>CURPBM</i></p>

<pre>!&gt;          CURPBM is INTEGER
!&gt;         The current problem in the current level in the overall
!&gt;         merge routine (counting from upper left to lower right).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, the eigenvalues of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvalues of the repaired matrix.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;         On entry, the eigenvectors of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvectors of the repaired tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         Contains the subdiagonal element used to create the rank-1
!&gt;         modification.
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which will reintegrate the
!&gt;         subproblem just solved back into sorted order,
!&gt;         ie. D( INDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (4*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array,
!&gt;                                 dimension (3*N+2*QSIZ*N)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (QSIZ*N)
!&gt; </pre>
<p><i>QSTORE</i></p>

<pre>!&gt;          QSTORE is DOUBLE PRECISION array, dimension (N**2+1)
!&gt;         Stores eigenvectors of submatrices encountered during
!&gt;         divide and conquer, packed together. QPTR points to
!&gt;         beginning of the submatrices.
!&gt; </pre>
<p><i>QPTR</i></p>

<pre>!&gt;          QPTR is INTEGER array, dimension (N+2)
!&gt;         List of indices pointing to beginning of submatrices stored
!&gt;         in QSTORE. The submatrices are numbered starting at the
!&gt;         bottom left of the divide and conquer tree, from left to
!&gt;         right and bottom to top.
!&gt; </pre>
<p><i>PRMPTR</i></p>

<pre>!&gt;          PRMPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in PERM a
!&gt;         level's permutation is stored.  PRMPTR(i+1) - PRMPTR(i)
!&gt;         indicates the size of the permutation and also the size of
!&gt;         the full, non-deflated problem.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N lg N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in GIVCOL a
!&gt;         level's Givens rotations are stored.  GIVPTR(i+1) - GIVPTR(i)
!&gt;         indicates the number of Givens rotations.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N lg N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension (2, N lg N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = 1, an eigenvalue did not converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
