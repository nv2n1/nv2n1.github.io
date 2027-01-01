---
title: "laed8(3)"
name: "laed8"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed8/"
description: "laed8 – laed8: D&C step: deflation"
---

<p>laed8 – laed8: D&amp;C step: deflation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claed8 (k, n, qsiz, q, ldq, d, rho, cutpnt, z, dlambda, q2, ldq2, w, indxp, indx, indxq, perm, givptr, givcol, givnum, info) CLAED8 used by CSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense. subroutine dlaed8 (icompq, k, n, qsiz, d, q, ldq, indxq, rho, cutpnt, z, dlambda, q2, ldq2, w, perm, givptr, givcol, givnum, indxp, indx, info) DLAED8 used by DSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense. subroutine slaed8 (icompq, k, n, qsiz, d, q, ldq, indxq, rho, cutpnt, z, dlambda, q2, ldq2, w, perm, givptr, givcol, givnum, indxp, indx, info) SLAED8 used by SSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense. subroutine zlaed8 (k, n, qsiz, q, ldq, d, rho, cutpnt, z, dlambda, q2, ldq2, w, indxp, indx, indxq, perm, givptr, givcol, givnum, info) ZLAED8 used by ZSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense.</p> <h2>Function Documentation</h2> <h3>subroutine claed8 (integer k, integer n, integer qsiz, complex, dimension( ldq, * ) q, integer ldq, real, dimension( * ) d, real rho, integer cutpnt, real, dimension( * ) z, real, dimension( * ) dlambda, complex, dimension( ldq2, * ) q2, integer ldq2, real, dimension( * ) w, integer, dimension( * ) indxp, integer, dimension( * ) indx, integer, dimension( * ) indxq, integer, dimension( * ) perm, integer givptr, integer, dimension( 2, * ) givcol, real, dimension( 2, * ) givnum, integer info)</h3>
<p><b>CLAED8</b> used by CSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAED8 merges the two sets of eigenvalues together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; eigenvalues are close together or if there is a tiny element in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;         Contains the number of non-deflated eigenvalues.
!&gt;         This is the order of the related secular equation.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the unitary matrix used to reduce
!&gt;         the dense or band matrix to tridiagonal form.
!&gt;         QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;         On entry, Q contains the eigenvectors of the partially solved
!&gt;         system which has been previously updated in matrix
!&gt;         multiplies with other partially solved eigensystems.
!&gt;         On exit, Q contains the trailing (N-K) updated eigenvectors
!&gt;         (those which were deflated) in its last N-K columns.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max( 1, N ).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, D contains the eigenvalues of the two submatrices to
!&gt;         be combined.  On exit, D contains the trailing (N-K) updated
!&gt;         eigenvalues (those which were deflated) sorted into increasing
!&gt;         order.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         Contains the off diagonal element associated with the rank-1
!&gt;         cut which originally split the two submatrices which are now
!&gt;         being recombined. RHO is modified during the computation to
!&gt;         the value required by SLAED3.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         Contains the location of the last eigenvalue in the leading
!&gt;         sub-matrix.  MIN(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (N)
!&gt;         On input this vector contains the updating vector (the last
!&gt;         row of the first sub-eigenvector matrix and the first row of
!&gt;         the second sub-eigenvector matrix).  The contents of Z are
!&gt;         destroyed during the updating process.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is REAL array, dimension (N)
!&gt;         Contains a copy of the first K eigenvalues which will be used
!&gt;         by SLAED3 to form the secular equation.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is COMPLEX array, dimension (LDQ2,N)
!&gt;         If ICOMPQ = 0, Q2 is not referenced.  Otherwise,
!&gt;         Contains a copy of the first K eigenvectors which will be used
!&gt;         by SLAED7 in a matrix multiply (SGEMM) to update the new
!&gt;         eigenvectors.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;         The leading dimension of the array Q2.  LDQ2 &gt;= max( 1, N ).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;         This will hold the first k values of the final
!&gt;         deflation-altered z-vector and will be passed to SLAED3.
!&gt; </pre>
<p><i>INDXP</i></p>

<pre>!&gt;          INDXP is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to place deflated
!&gt;         values of D at the end of the array. On output INDXP(1:K)
!&gt;         points to the nondeflated D-values and INDXP(K+1:N)
!&gt;         points to the deflated eigenvalues.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to sort the contents of
!&gt;         D into ascending order.
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which separately sorts the two
!&gt;         sub-problems in D into ascending order.  Note that elements in
!&gt;         the second half of this permutation must first have CUTPNT
!&gt;         added to their values in order to be accurate.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         Contains the number of Givens rotations which took place in
!&gt;         this subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension (2, N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaed8 (integer icompq, integer k, integer n, integer qsiz, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, double precision rho, integer cutpnt, double precision, dimension( * ) z, double precision, dimension( * ) dlambda, double precision, dimension( ldq2, * ) q2, integer ldq2, double precision, dimension( * ) w, integer, dimension( * ) perm, integer givptr, integer, dimension( 2, * ) givcol, double precision, dimension( 2, * ) givnum, integer, dimension( * ) indxp, integer, dimension( * ) indx, integer info)</h3>
<p><b>DLAED8</b> used by DSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED8 merges the two sets of eigenvalues together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; eigenvalues are close together or if there is a tiny element in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          = 0:  Compute eigenvalues only.
!&gt;          = 1:  Compute eigenvectors of original dense symmetric matrix
!&gt;                also.  On entry, Q contains the orthogonal matrix used
!&gt;                to reduce the original matrix to tridiagonal form.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         The number of non-deflated eigenvalues, and the order of the
!&gt;         related secular equation.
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
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, the eigenvalues of the two submatrices to be
!&gt;         combined.  On exit, the trailing (N-K) updated eigenvalues
!&gt;         (those which were deflated) sorted into increasing order.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;         If ICOMPQ = 0, Q is not referenced.  Otherwise,
!&gt;         on entry, Q contains the eigenvectors of the partially solved
!&gt;         system which has been previously updated in matrix
!&gt;         multiplies with other partially solved eigensystems.
!&gt;         On exit, Q contains the trailing (N-K) updated eigenvectors
!&gt;         (those which were deflated) in its last N-K columns.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         The permutation which separately sorts the two sub-problems
!&gt;         in D into ascending order.  Note that elements in the second
!&gt;         half of this permutation must first have CUTPNT added to
!&gt;         their values in order to be accurate.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         On entry, the off-diagonal element associated with the rank-1
!&gt;         cut which originally split the two submatrices which are now
!&gt;         being recombined.
!&gt;         On exit, RHO has been modified to the value required by
!&gt;         DLAED3.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         The location of the last eigenvalue in the leading
!&gt;         sub-matrix.  min(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, Z contains the updating vector (the last row of
!&gt;         the first sub-eigenvector matrix and the first row of the
!&gt;         second sub-eigenvector matrix).
!&gt;         On exit, the contents of Z are destroyed by the updating
!&gt;         process.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is DOUBLE PRECISION array, dimension (N)
!&gt;         A copy of the first K eigenvalues which will be used by
!&gt;         DLAED3 to form the secular equation.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is DOUBLE PRECISION array, dimension (LDQ2,N)
!&gt;         If ICOMPQ = 0, Q2 is not referenced.  Otherwise,
!&gt;         a copy of the first K eigenvectors which will be used by
!&gt;         DLAED7 in a matrix multiply (DGEMM) to update the new
!&gt;         eigenvectors.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;         The leading dimension of the array Q2.  LDQ2 &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;         The first k values of the final deflation-altered z-vector and
!&gt;         will be passed to DLAED3.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N)
!&gt;         The permutations (from deflation and sorting) to be applied
!&gt;         to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension (2, N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>INDXP</i></p>

<pre>!&gt;          INDXP is INTEGER array, dimension (N)
!&gt;         The permutation used to place deflated values of D at the end
!&gt;         of the array.  INDXP(1:K) points to the nondeflated D-values
!&gt;         and INDXP(K+1:N) points to the deflated eigenvalues.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;         The permutation used to sort the contents of D into ascending
!&gt;         order.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaed8 (integer icompq, integer k, integer n, integer qsiz, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, real rho, integer cutpnt, real, dimension( * ) z, real, dimension( * ) dlambda, real, dimension( ldq2, * ) q2, integer ldq2, real, dimension( * ) w, integer, dimension( * ) perm, integer givptr, integer, dimension( 2, * ) givcol, real, dimension( 2, * ) givnum, integer, dimension( * ) indxp, integer, dimension( * ) indx, integer info)</h3>
<p><b>SLAED8</b> used by SSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED8 merges the two sets of eigenvalues together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; eigenvalues are close together or if there is a tiny element in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ICOMPQ</i></p>
<pre>!&gt;          ICOMPQ is INTEGER
!&gt;          = 0:  Compute eigenvalues only.
!&gt;          = 1:  Compute eigenvectors of original dense symmetric matrix
!&gt;                also.  On entry, Q contains the orthogonal matrix used
!&gt;                to reduce the original matrix to tridiagonal form.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;         The number of non-deflated eigenvalues, and the order of the
!&gt;         related secular equation.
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
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, the eigenvalues of the two submatrices to be
!&gt;         combined.  On exit, the trailing (N-K) updated eigenvalues
!&gt;         (those which were deflated) sorted into increasing order.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;         If ICOMPQ = 0, Q is not referenced.  Otherwise,
!&gt;         on entry, Q contains the eigenvectors of the partially solved
!&gt;         system which has been previously updated in matrix
!&gt;         multiplies with other partially solved eigensystems.
!&gt;         On exit, Q contains the trailing (N-K) updated eigenvectors
!&gt;         (those which were deflated) in its last N-K columns.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         The permutation which separately sorts the two sub-problems
!&gt;         in D into ascending order.  Note that elements in the second
!&gt;         half of this permutation must first have CUTPNT added to
!&gt;         their values in order to be accurate.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         On entry, the off-diagonal element associated with the rank-1
!&gt;         cut which originally split the two submatrices which are now
!&gt;         being recombined.
!&gt;         On exit, RHO has been modified to the value required by
!&gt;         SLAED3.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         The location of the last eigenvalue in the leading
!&gt;         sub-matrix.  min(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (N)
!&gt;         On entry, Z contains the updating vector (the last row of
!&gt;         the first sub-eigenvector matrix and the first row of the
!&gt;         second sub-eigenvector matrix).
!&gt;         On exit, the contents of Z are destroyed by the updating
!&gt;         process.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is REAL array, dimension (N)
!&gt;         A copy of the first K eigenvalues which will be used by
!&gt;         SLAED3 to form the secular equation.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is REAL array, dimension (LDQ2,N)
!&gt;         If ICOMPQ = 0, Q2 is not referenced.  Otherwise,
!&gt;         a copy of the first K eigenvectors which will be used by
!&gt;         SLAED7 in a matrix multiply (SGEMM) to update the new
!&gt;         eigenvectors.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;         The leading dimension of the array Q2.  LDQ2 &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;         The first k values of the final deflation-altered z-vector and
!&gt;         will be passed to SLAED3.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N)
!&gt;         The permutations (from deflation and sorting) to be applied
!&gt;         to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         The number of Givens rotations which took place in this
!&gt;         subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension (2, N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>INDXP</i></p>

<pre>!&gt;          INDXP is INTEGER array, dimension (N)
!&gt;         The permutation used to place deflated values of D at the end
!&gt;         of the array.  INDXP(1:K) points to the nondeflated D-values
!&gt;         and INDXP(K+1:N) points to the deflated eigenvalues.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;         The permutation used to sort the contents of D into ascending
!&gt;         order.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine zlaed8 (integer k, integer n, integer qsiz, complex*16, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) d, double precision rho, integer cutpnt, double precision, dimension( * ) z, double precision, dimension( * ) dlambda, complex*16, dimension( ldq2, * ) q2, integer ldq2, double precision, dimension( * ) w, integer, dimension( * ) indxp, integer, dimension( * ) indx, integer, dimension( * ) indxq, integer, dimension( * ) perm, integer givptr, integer, dimension( 2, * ) givcol, double precision, dimension( 2, * ) givnum, integer info)</h3>
<p><b>ZLAED8</b> used by ZSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAED8 merges the two sets of eigenvalues together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; eigenvalues are close together or if there is a tiny element in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;         Contains the number of non-deflated eigenvalues.
!&gt;         This is the order of the related secular equation.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>QSIZ</i></p>

<pre>!&gt;          QSIZ is INTEGER
!&gt;         The dimension of the unitary matrix used to reduce
!&gt;         the dense or band matrix to tridiagonal form.
!&gt;         QSIZ &gt;= N if ICOMPQ = 1.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;         On entry, Q contains the eigenvectors of the partially solved
!&gt;         system which has been previously updated in matrix
!&gt;         multiplies with other partially solved eigensystems.
!&gt;         On exit, Q contains the trailing (N-K) updated eigenvectors
!&gt;         (those which were deflated) in its last N-K columns.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max( 1, N ).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, D contains the eigenvalues of the two submatrices to
!&gt;         be combined.  On exit, D contains the trailing (N-K) updated
!&gt;         eigenvalues (those which were deflated) sorted into increasing
!&gt;         order.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         Contains the off diagonal element associated with the rank-1
!&gt;         cut which originally split the two submatrices which are now
!&gt;         being recombined. RHO is modified during the computation to
!&gt;         the value required by DLAED3.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         Contains the location of the last eigenvalue in the leading
!&gt;         sub-matrix.  MIN(1,N) &lt;= CUTPNT &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (N)
!&gt;         On input this vector contains the updating vector (the last
!&gt;         row of the first sub-eigenvector matrix and the first row of
!&gt;         the second sub-eigenvector matrix).  The contents of Z are
!&gt;         destroyed during the updating process.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is DOUBLE PRECISION array, dimension (N)
!&gt;         Contains a copy of the first K eigenvalues which will be used
!&gt;         by DLAED3 to form the secular equation.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is COMPLEX*16 array, dimension (LDQ2,N)
!&gt;         If ICOMPQ = 0, Q2 is not referenced.  Otherwise,
!&gt;         Contains a copy of the first K eigenvectors which will be used
!&gt;         by DLAED7 in a matrix multiply (DGEMM) to update the new
!&gt;         eigenvectors.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;         The leading dimension of the array Q2.  LDQ2 &gt;= max( 1, N ).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;         This will hold the first k values of the final
!&gt;         deflation-altered z-vector and will be passed to DLAED3.
!&gt; </pre>
<p><i>INDXP</i></p>

<pre>!&gt;          INDXP is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to place deflated
!&gt;         values of D at the end of the array. On output INDXP(1:K)
!&gt;         points to the nondeflated D-values and INDXP(K+1:N)
!&gt;         points to the deflated eigenvalues.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;         This will contain the permutation used to sort the contents of
!&gt;         D into ascending order.
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         This contains the permutation which separately sorts the two
!&gt;         sub-problems in D into ascending order.  Note that elements in
!&gt;         the second half of this permutation must first have CUTPNT
!&gt;         added to their values in order to be accurate.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER
!&gt;         Contains the number of Givens rotations which took place in
!&gt;         this subproblem.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension (2, N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
