---
title: "larra(3)"
name: "larra"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larra/"
description: "larra – larra: step in stemr"
---

<p>larra – larra: step in stemr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarra (n, d, e, e2, spltol, tnrm, nsplit, isplit, info) DLARRA computes the splitting points with the specified threshold. subroutine slarra (n, d, e, e2, spltol, tnrm, nsplit, isplit, info) SLARRA computes the splitting points with the specified threshold.</p> <h2>Function Documentation</h2> <h3>subroutine dlarra (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) e2, double precision spltol, double precision tnrm, integer nsplit, integer, dimension( * ) isplit, integer info)</h3>
<p><b>DLARRA</b> computes the splitting points with the specified threshold.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Compute the splitting points with threshold SPLTOL.
!&gt; DLARRA sets any  off-diagonal elements to zero.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal
!&gt;          matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the subdiagonal
!&gt;          elements of the tridiagonal matrix T; E(N) need not be set.
!&gt;          On exit, the entries E( ISPLIT( I ) ), 1 &lt;= I &lt;= NSPLIT,
!&gt;          are set to zero, the other entries of E are untouched.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the SQUARES of the
!&gt;          subdiagonal elements of the tridiagonal matrix T;
!&gt;          E2(N) need not be set.
!&gt;          On exit, the entries E2( ISPLIT( I ) ),
!&gt;          1 &lt;= I &lt;= NSPLIT, have been set to zero
!&gt; </pre>
<p><i>SPLTOL</i></p>

<pre>!&gt;          SPLTOL is DOUBLE PRECISION
!&gt;          The threshold for splitting. Two criteria can be used:
!&gt;          SPLTOL&lt;0 : criterion based on absolute off-diagonal value
!&gt;          SPLTOL&gt;0 : criterion that preserves relative accuracy
!&gt; </pre>
<p><i>TNRM</i></p>

<pre>!&gt;          TNRM is DOUBLE PRECISION
!&gt;          The norm of the matrix.
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of blocks T splits into. 1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to ISPLIT(1),
!&gt;          the second of rows/columns ISPLIT(1)+1 through ISPLIT(2),
!&gt;          etc., and the NSPLIT-th consists of rows/columns
!&gt;          ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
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
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarra (integer n, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) e2, real spltol, real tnrm, integer nsplit, integer, dimension( * ) isplit, integer info)</h3>
<p><b>SLARRA</b> computes the splitting points with the specified threshold.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Compute the splitting points with threshold SPLTOL.
!&gt; SLARRA sets any  off-diagonal elements to zero.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal
!&gt;          matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the subdiagonal
!&gt;          elements of the tridiagonal matrix T; E(N) need not be set.
!&gt;          On exit, the entries E( ISPLIT( I ) ), 1 &lt;= I &lt;= NSPLIT,
!&gt;          are set to zero, the other entries of E are untouched.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is REAL array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the SQUARES of the
!&gt;          subdiagonal elements of the tridiagonal matrix T;
!&gt;          E2(N) need not be set.
!&gt;          On exit, the entries E2( ISPLIT( I ) ),
!&gt;          1 &lt;= I &lt;= NSPLIT, have been set to zero
!&gt; </pre>
<p><i>SPLTOL</i></p>

<pre>!&gt;          SPLTOL is REAL
!&gt;          The threshold for splitting. Two criteria can be used:
!&gt;          SPLTOL&lt;0 : criterion based on absolute off-diagonal value
!&gt;          SPLTOL&gt;0 : criterion that preserves relative accuracy
!&gt; </pre>
<p><i>TNRM</i></p>

<pre>!&gt;          TNRM is REAL
!&gt;          The norm of the matrix.
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of blocks T splits into. 1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to ISPLIT(1),
!&gt;          the second of rows/columns ISPLIT(1)+1 through ISPLIT(2),
!&gt;          etc., and the NSPLIT-th consists of rows/columns
!&gt;          ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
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
