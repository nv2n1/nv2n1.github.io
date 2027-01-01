---
title: "laed9(3)"
name: "laed9"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed9/"
description: "laed9 – laed9: D&C step: secular equation"
---

<p>laed9 – laed9: D&amp;C step: secular equation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaed9 (k, kstart, kstop, n, d, q, ldq, rho, dlambda, w, s, lds, info) DLAED9 used by DSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is dense. subroutine slaed9 (k, kstart, kstop, n, d, q, ldq, rho, dlambda, w, s, lds, info) SLAED9 used by SSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is dense.</p> <h2>Function Documentation</h2> <h3>subroutine dlaed9 (integer k, integer kstart, integer kstop, integer n, double precision, dimension( * ) d, double precision, dimension( ldq, * ) q, integer ldq, double precision rho, double precision, dimension( * ) dlambda, double precision, dimension( * ) w, double precision, dimension( lds, * ) s, integer lds, integer info)</h3>
<p><b>DLAED9</b> used by DSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED9 finds the roots of the secular equation, as defined by the
!&gt; values in D, Z, and RHO, between KSTART and KSTOP.  It makes the
!&gt; appropriate calls to DLAED4 and then stores the new matrix of
!&gt; eigenvectors for use in calculating the next level of Z vectors.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;          The number of terms in the rational function to be solved by
!&gt;          DLAED4.  K &gt;= 0.
!&gt; </pre>
<p><i>KSTART</i></p>

<pre>!&gt;          KSTART is INTEGER
!&gt; </pre>
<p><i>KSTOP</i></p>

<pre>!&gt;          KSTOP is INTEGER
!&gt;          The updated eigenvalues Lambda(I), KSTART &lt;= I &lt;= KSTOP
!&gt;          are to be computed.  1 &lt;= KSTART &lt;= KSTOP &lt;= K.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns in the Q matrix.
!&gt;          N &gt;= K (delation may result in N &gt; K).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          D(I) contains the updated eigenvalues
!&gt;          for KSTART &lt;= I &lt;= KSTOP.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= max( 1, N ).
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
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (K)
!&gt;          The first K elements of this array contain the components
!&gt;          of the deflation-adjusted updating vector.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (LDS, K)
!&gt;          Will contain the eigenvectors of the repaired matrix which
!&gt;          will be stored for subsequent Z vector calculation and
!&gt;          multiplied by the previously accumulated eigenvectors
!&gt;          to update the system.
!&gt; </pre>
<p><i>LDS</i></p>

<pre>!&gt;          LDS is INTEGER
!&gt;          The leading dimension of S.  LDS &gt;= max( 1, K ).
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaed9 (integer k, integer kstart, integer kstop, integer n, real, dimension( * ) d, real, dimension( ldq, * ) q, integer ldq, real rho, real, dimension( * ) dlambda, real, dimension( * ) w, real, dimension( lds, * ) s, integer lds, integer info)</h3>
<p><b>SLAED9</b> used by SSTEDC. Finds the roots of the secular equation and updates the eigenvectors. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED9 finds the roots of the secular equation, as defined by the
!&gt; values in D, Z, and RHO, between KSTART and KSTOP.  It makes the
!&gt; appropriate calls to SLAED4 and then stores the new matrix of
!&gt; eigenvectors for use in calculating the next level of Z vectors.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>K</i></p>
<pre>!&gt;          K is INTEGER
!&gt;          The number of terms in the rational function to be solved by
!&gt;          SLAED4.  K &gt;= 0.
!&gt; </pre>
<p><i>KSTART</i></p>

<pre>!&gt;          KSTART is INTEGER
!&gt; </pre>
<p><i>KSTOP</i></p>

<pre>!&gt;          KSTOP is INTEGER
!&gt;          The updated eigenvalues Lambda(I), KSTART &lt;= I &lt;= KSTOP
!&gt;          are to be computed.  1 &lt;= KSTART &lt;= KSTOP &lt;= K.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows and columns in the Q matrix.
!&gt;          N &gt;= K (delation may result in N &gt; K).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          D(I) contains the updated eigenvalues
!&gt;          for KSTART &lt;= I &lt;= KSTOP.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= max( 1, N ).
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
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (K)
!&gt;          The first K elements of this array contain the components
!&gt;          of the deflation-adjusted updating vector.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (LDS, K)
!&gt;          Will contain the eigenvectors of the repaired matrix which
!&gt;          will be stored for subsequent Z vector calculation and
!&gt;          multiplied by the previously accumulated eigenvectors
!&gt;          to update the system.
!&gt; </pre>
<p><i>LDS</i></p>

<pre>!&gt;          LDS is INTEGER
!&gt;          The leading dimension of S.  LDS &gt;= max( 1, K ).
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
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
