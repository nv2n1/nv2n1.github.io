---
title: "laed1(3)"
name: "laed1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed1/"
description: "laed1 – laed1: D&C step: merge subproblems"
---

<p>laed1 – laed1: D&amp;C step: merge subproblems</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaed1 (n, d, q, ldq, indxq, rho, cutpnt, work, iwork, info) DLAED1 used by DSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is tridiagonal. subroutine slaed1 (n, d, q, ldq, indxq, rho, cutpnt, work, iwork, info) SLAED1 used by SSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is tridiagonal.</p> <h2>Function Documentation</h2> <h3>subroutine dlaed1 (integer n, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, double precision rho, integer cutpnt, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLAED1</b> used by DSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is tridiagonal.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED1 computes the updated eigensystem of a diagonal
!&gt; matrix after modification by a rank-one symmetric matrix.  This
!&gt; routine is used only for the eigenproblem which requires all
!&gt; eigenvalues and eigenvectors of a tridiagonal matrix.  DLAED7 handles
!&gt; the case in which eigenvalues only or eigenvalues and eigenvectors
!&gt; of a full symmetric matrix (which was reduced to tridiagonal form)
!&gt; are desired.
!&gt;
!&gt;   T = Q(in) ( D(in) + RHO * Z*Z**T ) Q**T(in) = Q(out) * D(out) * Q**T(out)
!&gt;
!&gt;    where Z = Q**T*u, u is a vector of length N with ones in the
!&gt;    CUTPNT and CUTPNT + 1 th elements and zeros elsewhere.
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
!&gt;       equation via the routine DLAED4 (as called by DLAED3).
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
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry, the eigenvalues of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvalues of the repaired matrix.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;         On entry, the eigenvectors of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvectors of the repaired tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         On entry, the permutation which separately sorts the two
!&gt;         subproblems in D into ascending order.
!&gt;         On exit, the permutation which will reintegrate the
!&gt;         subproblems back into sorted order,
!&gt;         i.e. D( INDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;         The subdiagonal entry used to create the rank-1 modification.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         The location of the last eigenvalue in the leading sub-matrix.
!&gt;         min(1,N) &lt;= CUTPNT &lt;= N/2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N + N**2)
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h3>subroutine slaed1 (integer n, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, integer, dimension( * ) indxq, real rho, integer cutpnt, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLAED1</b> used by SSTEDC. Computes the updated eigensystem of a diagonal matrix after modification by a rank-one symmetric matrix. Used when the original matrix is tridiagonal.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED1 computes the updated eigensystem of a diagonal
!&gt; matrix after modification by a rank-one symmetric matrix.  This
!&gt; routine is used only for the eigenproblem which requires all
!&gt; eigenvalues and eigenvectors of a tridiagonal matrix.  SLAED7 handles
!&gt; the case in which eigenvalues only or eigenvalues and eigenvectors
!&gt; of a full symmetric matrix (which was reduced to tridiagonal form)
!&gt; are desired.
!&gt;
!&gt;   T = Q(in) ( D(in) + RHO * Z*Z**T ) Q**T(in) = Q(out) * D(out) * Q**T(out)
!&gt;
!&gt;    where Z = Q**T*u, u is a vector of length N with ones in the
!&gt;    CUTPNT and CUTPNT + 1 th elements and zeros elsewhere.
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
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry, the eigenvalues of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvalues of the repaired matrix.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;         On entry, the eigenvectors of the rank-1-perturbed matrix.
!&gt;         On exit, the eigenvectors of the repaired tridiagonal matrix.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;         The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>INDXQ</i></p>

<pre>!&gt;          INDXQ is INTEGER array, dimension (N)
!&gt;         On entry, the permutation which separately sorts the two
!&gt;         subproblems in D into ascending order.
!&gt;         On exit, the permutation which will reintegrate the
!&gt;         subproblems back into sorted order,
!&gt;         i.e. D( INDXQ( I = 1, N ) ) will be in ascending order.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;         The subdiagonal entry used to create the rank-1 modification.
!&gt; </pre>
<p><i>CUTPNT</i></p>

<pre>!&gt;          CUTPNT is INTEGER
!&gt;         The location of the last eigenvalue in the leading sub-matrix.
!&gt;         min(1,N) &lt;= CUTPNT &lt;= N/2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N + N**2)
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
