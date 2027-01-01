---
title: "laneg(3)"
name: "laneg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laneg/"
description: "laneg – laneg: Sturm count"
---

<p>laneg – laneg: Sturm count</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function dlaneg (n, d, lld, sigma, pivmin, r) DLANEG computes the Sturm count. integer function slaneg (n, d, lld, sigma, pivmin, r) SLANEG computes the Sturm count.</p> <h2>Function Documentation</h2> <h3>integer function dlaneg (integer n, double precision, dimension( * ) d, double precision, dimension( * ) lld, double precision sigma, double precision pivmin, integer r)</h3>
<p><b>DLANEG</b> computes the Sturm count.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANEG computes the Sturm count, the number of negative pivots
!&gt; encountered while factoring tridiagonal T - sigma I = L D L^T.
!&gt; This implementation works directly on the factors without forming
!&gt; the tridiagonal matrix T.  The Sturm count is also the number of
!&gt; eigenvalues of T less than sigma.
!&gt;
!&gt; This routine is called from DLARRB.
!&gt;
!&gt; The current routine does not use the PIVMIN parameter but rather
!&gt; requires IEEE-754 propagation of Infinities and NaNs.  This
!&gt; routine also has no input range restrictions but does require
!&gt; default exception handling such that x/0 produces Inf when x is
!&gt; non-zero, and Inf/Inf produces NaN.  For more information, see:
!&gt;
!&gt;   Marques, Riedy, and Voemel,  SIAM Journal on
!&gt;   Scientific Computing, v28, n5, 2006.  DOI 10.1137/050641624
!&gt;   (Tech report version in LAWN 172 with the same title.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (N-1) elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is DOUBLE PRECISION
!&gt;          Shift amount in T - sigma I = L D L^T.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot in the Sturm sequence.  May be used
!&gt;          when zero pivots are encountered on non-IEEE-754
!&gt;          architectures.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is INTEGER
!&gt;          The twist index for the twisted factorization that is used
!&gt;          for the negcount.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
<br/>
Jason Riedy, University of California, Berkeley, USA
</p> <h3>integer function slaneg (integer n, real, dimension( * ) d, real, dimension( * ) lld, real sigma, real pivmin, integer r)</h3>
<p><b>SLANEG</b> computes the Sturm count.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANEG computes the Sturm count, the number of negative pivots
!&gt; encountered while factoring tridiagonal T - sigma I = L D L^T.
!&gt; This implementation works directly on the factors without forming
!&gt; the tridiagonal matrix T.  The Sturm count is also the number of
!&gt; eigenvalues of T less than sigma.
!&gt;
!&gt; This routine is called from SLARRB.
!&gt;
!&gt; The current routine does not use the PIVMIN parameter but rather
!&gt; requires IEEE-754 propagation of Infinities and NaNs.  This
!&gt; routine also has no input range restrictions but does require
!&gt; default exception handling such that x/0 produces Inf when x is
!&gt; non-zero, and Inf/Inf produces NaN.  For more information, see:
!&gt;
!&gt;   Marques, Riedy, and Voemel,  SIAM Journal on
!&gt;   Scientific Computing, v28, n5, 2006.  DOI 10.1137/050641624
!&gt;   (Tech report version in LAWN 172 with the same title.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is REAL array, dimension (N-1)
!&gt;          The (N-1) elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is REAL
!&gt;          Shift amount in T - sigma I = L D L^T.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot in the Sturm sequence.  May be used
!&gt;          when zero pivots are encountered on non-IEEE-754
!&gt;          architectures.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is INTEGER
!&gt;          The twist index for the twisted factorization that is used
!&gt;          for the negcount.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
<br/>
Jason Riedy, University of California, Berkeley, USA
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
