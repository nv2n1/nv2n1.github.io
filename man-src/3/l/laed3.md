---
title: "laed3(3)"
name: "laed3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed3/"
description: "laed3 – laed3: D&C step: secular equation"
---

<p>laed3 – laed3: D&amp;C step: secular equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaed3 (k, n, n1, d, q, ldq, rho, dlambda, q2, indx, ctot, w, s, info) DLAED3 used by DSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is tridiagonal. subroutine slaed3 (k, n, n1, d, q, ldq, rho, dlambda, q2, indx, ctot, w, s, info) SLAED3 used by SSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is tridiagonal.</p> <h2>Function Documentation</h2> <h3>subroutine dlaed3 (integer k, integer n, integer n1, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, double precision rho, double precision, dimension( * ) dlambda, double precision, dimension( * ) q2, integer, dimension( * ) indx, integer, dimension( * ) ctot, double precision, dimension( * ) w, double precision, dimension( * ) s, integer info)</h3>
<p><b>DLAED3</b> used by DSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is tridiagonal.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED3 finds the roots of the secular equation, as defined by the
!&gt; values in D, W, and RHO, between 1 and K.  It makes the
!&gt; appropriate calls to DLAED4 and then updates the eigenvectors by
!&gt; multiplying the matrix of eigenvectors of the pair of eigensystems
!&gt; being combined by the matrix of eigenvectors of the K-by-K system
!&gt; which is solved here.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;          The number of terms in the rational function to be solved by
!&gt;          DLAED4.  K &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns in the Q matrix.
!&gt;          N &gt;= K (deflation may result in N&gt;K).
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          The location of the last eigenvalue in the leading submatrix.
!&gt;          min(1,N) &lt;= N1 &lt;= N/2.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          D(I) contains the updated eigenvalues for
!&gt;          1 &lt;= I &lt;= K.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          Initially the first K columns are used as workspace.
!&gt;          On output the columns 1 to K contain
!&gt;          the updated eigenvectors.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;          The value of the parameter in the rank one update equation.
!&gt;          RHO &gt;= 0 required.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is DOUBLE PRECISION array, dimension (K)
!&gt;          The first K elements of this array contain the old roots
!&gt;          of the deflated updating problem.  These are the poles
!&gt;          of the secular equation.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is DOUBLE PRECISION array, dimension (LDQ2*N)
!&gt;          The first K columns of this matrix contain the non-deflated
!&gt;          eigenvectors for the split problem.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;          The permutation used to arrange the columns of the deflated
!&gt;          Q matrix into three groups (see DLAED2).
!&gt;          The rows of the eigenvectors found by DLAED4 must be likewise
!&gt;          permuted before the matrix multiply can take place.
!&gt; </pre>
<p><i>CTOT</i></p>

<pre>!&gt;          CTOT is INTEGER array, dimension (4)
!&gt;          A count of the total number of the various types of columns
!&gt;          in Q, as described in INDX.  The fourth column type is any
!&gt;          column which has been deflated.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (K)
!&gt;          The first K elements of this array contain the components
!&gt;          of the deflation-adjusted updating vector. Destroyed on
!&gt;          output.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N1 + 1)*K
!&gt;          Will contain the eigenvectors of the repaired matrix which
!&gt;          will be multiplied by the previously accumulated eigenvectors
!&gt;          to update the system.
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
<br/> Modified by Francoise Tisseur, University of Tennessee</p> <h3>subroutine slaed3 (integer k, integer n, integer n1, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, real rho, real, dimension( * ) dlambda, real, dimension( * ) q2, integer, dimension( * ) indx, integer, dimension( * ) ctot, real, dimension( * ) w, real, dimension( * ) s, integer info)</h3>
<p><b>SLAED3</b> used by SSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is tridiagonal.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED3 finds the roots of the secular equation, as defined by the
!&gt; values in D, W, and RHO, between 1 and K.  It makes the
!&gt; appropriate calls to SLAED4 and then updates the eigenvectors by
!&gt; multiplying the matrix of eigenvectors of the pair of eigensystems
!&gt; being combined by the matrix of eigenvectors of the K-by-K system
!&gt; which is solved here.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;          The number of terms in the rational function to be solved by
!&gt;          SLAED4.  K &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns in the Q matrix.
!&gt;          N &gt;= K (deflation may result in N&gt;K).
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          The location of the last eigenvalue in the leading submatrix.
!&gt;          min(1,N) &lt;= N1 &lt;= N/2.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          D(I) contains the updated eigenvalues for
!&gt;          1 &lt;= I &lt;= K.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          Initially the first K columns are used as workspace.
!&gt;          On output the columns 1 to K contain
!&gt;          the updated eigenvectors.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;          The value of the parameter in the rank one update equation.
!&gt;          RHO &gt;= 0 required.
!&gt; </pre>
<p><i>DLAMBDA</i></p>

<pre>!&gt;          DLAMBDA is REAL array, dimension (K)
!&gt;          The first K elements of this array contain the old roots
!&gt;          of the deflated updating problem.  These are the poles
!&gt;          of the secular equation.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is REAL array, dimension (LDQ2*N)
!&gt;          The first K columns of this matrix contain the non-deflated
!&gt;          eigenvectors for the split problem.
!&gt; </pre>
<p><i>INDX</i></p>

<pre>!&gt;          INDX is INTEGER array, dimension (N)
!&gt;          The permutation used to arrange the columns of the deflated
!&gt;          Q matrix into three groups (see SLAED2).
!&gt;          The rows of the eigenvectors found by SLAED4 must be likewise
!&gt;          permuted before the matrix multiply can take place.
!&gt; </pre>
<p><i>CTOT</i></p>

<pre>!&gt;          CTOT is INTEGER array, dimension (4)
!&gt;          A count of the total number of the various types of columns
!&gt;          in Q, as described in INDX.  The fourth column type is any
!&gt;          column which has been deflated.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (K)
!&gt;          The first K elements of this array contain the components
!&gt;          of the deflation-adjusted updating vector. Destroyed on
!&gt;          output.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N1 + 1)*K
!&gt;          Will contain the eigenvectors of the repaired matrix which
!&gt;          will be multiplied by the previously accumulated eigenvectors
!&gt;          to update the system.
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
