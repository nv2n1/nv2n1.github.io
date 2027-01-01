---
title: "larrf(3)"
name: "larrf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrf/"
description: "larrf – larrf: step in stemr, find relative robust representation (RRR)"
---

<p>larrf – larrf: step in stemr, find relative robust representation (RRR)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarrf (n, d, l, ld, clstrt, clend, w, wgap, werr, spdiam, clgapl, clgapr, pivmin, sigma, dplus, lplus, work, info) DLARRF finds a new relatively robust representation such that at least one of the eigenvalues is relatively isolated. subroutine slarrf (n, d, l, ld, clstrt, clend, w, wgap, werr, spdiam, clgapl, clgapr, pivmin, sigma, dplus, lplus, work, info) SLARRF finds a new relatively robust representation such that at least one of the eigenvalues is relatively isolated.</p> <h2>Function Documentation</h2> <h3>subroutine dlarrf (integer n, double precision, dimension( * ) d, double precision, dimension( * ) l, double precision, dimension( * ) ld, integer clstrt, integer clend, double precision, dimension( * ) w, double precision, dimension( * ) wgap, double precision, dimension( * ) werr, double precision spdiam, double precision clgapl, double precision clgapr, double precision pivmin, double precision sigma, double precision, dimension( * ) dplus, double precision, dimension( * ) lplus, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLARRF</b> finds a new relatively robust representation such that at least one of the eigenvalues is relatively isolated.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given the initial representation L D L^T and its cluster of close
!&gt; eigenvalues (in a relative measure), W( CLSTRT ), W( CLSTRT+1 ), ...
!&gt; W( CLEND ), DLARRF finds a new relatively robust representation
!&gt; L D L^T - SIGMA I = L(+) D(+) L(+)^T such that at least one of the
!&gt; eigenvalues of L(+) D(+) L(+)^T is relatively isolated.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix (subblock, if the matrix split).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (N-1) subdiagonal elements of the unit bidiagonal
!&gt;          matrix L.
!&gt; </pre>
<p><i>LD</i></p>

<pre>!&gt;          LD is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (N-1) elements L(i)*D(i).
!&gt; </pre>
<p><i>CLSTRT</i></p>

<pre>!&gt;          CLSTRT is INTEGER
!&gt;          The index of the first eigenvalue in the cluster.
!&gt; </pre>
<p><i>CLEND</i></p>

<pre>!&gt;          CLEND is INTEGER
!&gt;          The index of the last eigenvalue in the cluster.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension
!&gt;          dimension is &gt;=  (CLEND-CLSTRT+1)
!&gt;          The eigenvalue APPROXIMATIONS of L D L^T in ascending order.
!&gt;          W( CLSTRT ) through W( CLEND ) form the cluster of relatively
!&gt;          close eigenalues.
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is DOUBLE PRECISION array, dimension
!&gt;          dimension is &gt;=  (CLEND-CLSTRT+1)
!&gt;          The separation from the right neighbor eigenvalue in W.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION array, dimension
!&gt;          dimension is  &gt;=  (CLEND-CLSTRT+1)
!&gt;          WERR contain the semiwidth of the uncertainty
!&gt;          interval of the corresponding eigenvalue APPROXIMATION in W
!&gt; </pre>
<p><i>SPDIAM</i></p>

<pre>!&gt;          SPDIAM is DOUBLE PRECISION
!&gt;          estimate of the spectral diameter obtained from the
!&gt;          Gerschgorin intervals
!&gt; </pre>
<p><i>CLGAPL</i></p>

<pre>!&gt;          CLGAPL is DOUBLE PRECISION
!&gt; </pre>
<p><i>CLGAPR</i></p>

<pre>!&gt;          CLGAPR is DOUBLE PRECISION
!&gt;          absolute gap on each end of the cluster.
!&gt;          Set by the calling routine to protect against shifts too close
!&gt;          to eigenvalues outside the cluster.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot allowed in the Sturm sequence.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is DOUBLE PRECISION
!&gt;          The shift used to form L(+) D(+) L(+)^T.
!&gt; </pre>
<p><i>DPLUS</i></p>

<pre>!&gt;          DPLUS is DOUBLE PRECISION array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D(+).
!&gt; </pre>
<p><i>LPLUS</i></p>

<pre>!&gt;          LPLUS is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The first (N-1) elements of LPLUS contain the subdiagonal
!&gt;          elements of the unit bidiagonal matrix L(+).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          Signals processing OK (=0) or failure (=1)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarrf (integer n, real, dimension( * ) d, real, dimension( * ) l, real, dimension( * ) ld, integer clstrt, integer clend, real, dimension( * ) w, real, dimension( * ) wgap, real, dimension( * ) werr, real spdiam, real clgapl, real clgapr, real pivmin, real sigma, real, dimension( * ) dplus, real, dimension( * ) lplus, real, dimension( * ) work, integer info)</h3>
<p><b>SLARRF</b> finds a new relatively robust representation such that at least one of the eigenvalues is relatively isolated.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given the initial representation L D L^T and its cluster of close
!&gt; eigenvalues (in a relative measure), W( CLSTRT ), W( CLSTRT+1 ), ...
!&gt; W( CLEND ), SLARRF finds a new relatively robust representation
!&gt; L D L^T - SIGMA I = L(+) D(+) L(+)^T such that at least one of the
!&gt; eigenvalues of L(+) D(+) L(+)^T is relatively isolated.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix (subblock, if the matrix split).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is REAL array, dimension (N-1)
!&gt;          The (N-1) subdiagonal elements of the unit bidiagonal
!&gt;          matrix L.
!&gt; </pre>
<p><i>LD</i></p>

<pre>!&gt;          LD is REAL array, dimension (N-1)
!&gt;          The (N-1) elements L(i)*D(i).
!&gt; </pre>
<p><i>CLSTRT</i></p>

<pre>!&gt;          CLSTRT is INTEGER
!&gt;          The index of the first eigenvalue in the cluster.
!&gt; </pre>
<p><i>CLEND</i></p>

<pre>!&gt;          CLEND is INTEGER
!&gt;          The index of the last eigenvalue in the cluster.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension
!&gt;          dimension is &gt;=  (CLEND-CLSTRT+1)
!&gt;          The eigenvalue APPROXIMATIONS of L D L^T in ascending order.
!&gt;          W( CLSTRT ) through W( CLEND ) form the cluster of relatively
!&gt;          close eigenalues.
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is REAL array, dimension
!&gt;          dimension is &gt;=  (CLEND-CLSTRT+1)
!&gt;          The separation from the right neighbor eigenvalue in W.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL array, dimension
!&gt;          dimension is &gt;=  (CLEND-CLSTRT+1)
!&gt;          WERR contain the semiwidth of the uncertainty
!&gt;          interval of the corresponding eigenvalue APPROXIMATION in W
!&gt; </pre>
<p><i>SPDIAM</i></p>

<pre>!&gt;          SPDIAM is REAL
!&gt;          estimate of the spectral diameter obtained from the
!&gt;          Gerschgorin intervals
!&gt; </pre>
<p><i>CLGAPL</i></p>

<pre>!&gt;          CLGAPL is REAL
!&gt; </pre>
<p><i>CLGAPR</i></p>

<pre>!&gt;          CLGAPR is REAL
!&gt;          absolute gap on each end of the cluster.
!&gt;          Set by the calling routine to protect against shifts too close
!&gt;          to eigenvalues outside the cluster.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot allowed in the Sturm sequence.
!&gt; </pre>
<p><i>SIGMA</i></p>

<pre>!&gt;          SIGMA is REAL
!&gt;          The shift used to form L(+) D(+) L(+)^T.
!&gt; </pre>
<p><i>DPLUS</i></p>

<pre>!&gt;          DPLUS is REAL array, dimension (N)
!&gt;          The N diagonal elements of the diagonal matrix D(+).
!&gt; </pre>
<p><i>LPLUS</i></p>

<pre>!&gt;          LPLUS is REAL array, dimension (N-1)
!&gt;          The first (N-1) elements of LPLUS contain the subdiagonal
!&gt;          elements of the unit bidiagonal matrix L(+).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          Signals processing OK (=0) or failure (=1)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
