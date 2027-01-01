---
title: "laed2(3)"
name: "laed2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed2/"
description: "laed2 – laed2: D&C step: deflation"
---

<p>laed2 – laed2: D&amp;C step: deflation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaed2 (k, n, n1, d, q, ldq, indxq, rho, z, dlambda, w, q2, indx, indxc, indxp, coltyp, info) DLAED2 used by DSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is tridiagonal. subroutine slaed2 (k, n, n1, d, q, ldq, indxq, rho, z, dlambda, w, q2, indx, indxc, indxp, coltyp, info) SLAED2 used by SSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is tridiagonal.</p> <h2>Function Documentation</h2> <h3>subroutine dlaed2 (integer k, integer n, integer n1, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, double precision rho, double precision, dimension( * ) z, double precision, dimension( * ) dlambda, double precision, dimension( * ) w, double precision, dimension( * ) q2, integer, dimension( * ) indx, integer, dimension( * ) indxc, integer, dimension( * ) indxp, integer, dimension( * ) coltyp, integer info)</h3>
<p><b>DLAED2</b> used by DSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is tridiagonal.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED2 merges the two sets of eigenvalues together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; eigenvalues are close together or if there is a tiny entry in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;         The number of non-deflated eigenvalues, and the order of the
!&gt;         related secular equation. 0 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;         The location of the last eigenvalue in the leading sub-matrix.
!&gt;         min(1,N) &lt;= N1 &lt;= N/2.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, D contains the eigenvalues of the two submatrices to
!&gt;         be combined.
!&gt;         On exit, D contains the trailing (N-K) updated eigenvalues
!&gt;         (those which were deflated) sorted into increasing order.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;         On entry, Q contains the eigenvectors of two submatrices in
!&gt;         the two square blocks with corners at (1,1), (N1,N1)
!&gt;         and (N1+1, N1+1), (N,N).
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
!&gt;         half of this permutation must first have N1 added to their
!&gt;         values. Destroyed on exit.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         On entry, the off-diagonal element associated with the rank-1
!&gt;         cut which originally split the two submatrices which are now
!&gt;         being recombined.
!&gt;         On exit, RHO has been modified to the value required by
!&gt;         DLAED3.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, Z contains the updating vector (the last
!&gt;         row of the first sub-eigenvector matrix and the first row of
!&gt;         the second sub-eigenvector matrix).
!&gt;         On exit, the contents of Z have been destroyed by the updating
!&gt;         process.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is DOUBLE PRECISION array, dimension (N)
!&gt;         A copy of the first K eigenvalues which will be used by
!&gt;         DLAED3 to form the secular equation.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;         The first k values of the final deflation-altered z-vector
!&gt;         which will be passed to DLAED3.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is DOUBLE PRECISION array, dimension (N1**2+(N-N1)**2)
!&gt;         A copy of the first K eigenvectors which will be used by
!&gt;         DLAED3 in a matrix multiply (DGEMM) to solve for the new
!&gt;         eigenvectors.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;         The permutation used to sort the contents of DLAMBDA into
!&gt;         ascending order.
!&gt; </pre>
<p><i>INDXC</i></p>

<pre>!&gt;          INDXC is INTEGER array, dimension (N)
!&gt;         The permutation used to arrange the columns of the deflated
!&gt;         Q matrix into three groups:  the first group contains non-zero
!&gt;         elements only at and above N1, the second contains
!&gt;         non-zero elements only below N1, and the third is dense.
!&gt; </pre>
<p><i>INDXP</i></p>

<pre>!&gt;          INDXP is INTEGER array, dimension (N)
!&gt;         The permutation used to place deflated values of D at the end
!&gt;         of the array.  INDXP(1:K) points to the nondeflated D-values
!&gt;         and INDXP(K+1:N) points to the deflated eigenvalues.
!&gt; </pre>
<p><i>COLTYP</i></p>

<pre>!&gt;          COLTYP is INTEGER array, dimension (N)
!&gt;         During execution, a label which will indicate which of the
!&gt;         following types a column in the Q2 matrix is:
!&gt;         1 : non-zero in the upper half only;
!&gt;         2 : dense;
!&gt;         3 : non-zero in the lower half only;
!&gt;         4 : deflated.
!&gt;         On exit, COLTYP(i) is the number of columns of type i,
!&gt;         for i=1 to 4 only.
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h3>subroutine slaed2 (integer k, integer n, integer n1, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, real rho, real, dimension( * ) z, real, dimension( * ) dlambda, real, dimension( * ) w, real, dimension( * ) q2, integer, dimension( * ) indx, integer, dimension( * ) indxc, integer, dimension( * ) indxp, integer, dimension( * ) coltyp, integer info)</h3>
<p><b>SLAED2</b> used by SSTEDC. Merges eigenvalues and deflates secular equation. Used when the original matrix is tridiagonal.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED2 merges the two sets of eigenvalues together into a single
!&gt; sorted set.  Then it tries to deflate the size of the problem.
!&gt; There are two ways in which deflation can occur:  when two or more
!&gt; eigenvalues are close together or if there is a tiny entry in the
!&gt; Z vector.  For each such occurrence the order of the related secular
!&gt; equation problem is reduced by one.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;         The number of non-deflated eigenvalues, and the order of the
!&gt;         related secular equation. 0 &lt;= K &lt;=N.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;         The location of the last eigenvalue in the leading sub-matrix.
!&gt;         min(1,N) &lt;= N1 &lt;= N/2.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, D contains the eigenvalues of the two submatrices to
!&gt;         be combined.
!&gt;         On exit, D contains the trailing (N-K) updated eigenvalues
!&gt;         (those which were deflated) sorted into increasing order.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;         On entry, Q contains the eigenvectors of two submatrices in
!&gt;         the two square blocks with corners at (1,1), (N1,N1)
!&gt;         and (N1+1, N1+1), (N,N).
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
!&gt;         half of this permutation must first have N1 added to their
!&gt;         values. Destroyed on exit.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         On entry, the off-diagonal element associated with the rank-1
!&gt;         cut which originally split the two submatrices which are now
!&gt;         being recombined.
!&gt;         On exit, RHO has been modified to the value required by
!&gt;         SLAED3.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (N)
!&gt;         On entry, Z contains the updating vector (the last
!&gt;         row of the first sub-eigenvector matrix and the first row of
!&gt;         the second sub-eigenvector matrix).
!&gt;         On exit, the contents of Z have been destroyed by the updating
!&gt;         process.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is REAL array, dimension (N)
!&gt;         A copy of the first K eigenvalues which will be used by
!&gt;         SLAED3 to form the secular equation.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;         The first k values of the final deflation-altered z-vector
!&gt;         which will be passed to SLAED3.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is REAL array, dimension (N1**2+(N-N1)**2)
!&gt;         A copy of the first K eigenvectors which will be used by
!&gt;         SLAED3 in a matrix multiply (SGEMM) to solve for the new
!&gt;         eigenvectors.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;         The permutation used to sort the contents of DLAMBDA into
!&gt;         ascending order.
!&gt; </pre>
<p><i>INDXC</i></p>

<pre>!&gt;          INDXC is INTEGER array, dimension (N)
!&gt;         The permutation used to arrange the columns of the deflated
!&gt;         Q matrix into three groups:  the first group contains non-zero
!&gt;         elements only at and above N1, the second contains
!&gt;         non-zero elements only below N1, and the third is dense.
!&gt; </pre>
<p><i>INDXP</i></p>

<pre>!&gt;          INDXP is INTEGER array, dimension (N)
!&gt;         The permutation used to place deflated values of D at the end
!&gt;         of the array.  INDXP(1:K) points to the nondeflated D-values
!&gt;         and INDXP(K+1:N) points to the deflated eigenvalues.
!&gt; </pre>
<p><i>COLTYP</i></p>

<pre>!&gt;          COLTYP is INTEGER array, dimension (N)
!&gt;         During execution, a label which will indicate which of the
!&gt;         following types a column in the Q2 matrix is:
!&gt;         1 : non-zero in the upper half only;
!&gt;         2 : dense;
!&gt;         3 : non-zero in the lower half only;
!&gt;         4 : deflated.
!&gt;         On exit, COLTYP(i) is the number of columns of type i,
!&gt;         for i=1 to 4 only.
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
