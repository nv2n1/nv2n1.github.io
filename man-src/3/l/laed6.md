---
title: "laed6(3)"
name: "laed6"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laed6/"
description: "laed6 – laed6: D&C step: secular equation Newton step"
---

<p>laed6 – laed6: D&amp;C step: secular equation Newton step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaed6 (kniter, orgati, rho, d, z, finit, tau, info) DLAED6 used by DSTEDC. Computes one Newton step in solution of the secular equation. subroutine slaed6 (kniter, orgati, rho, d, z, finit, tau, info) SLAED6 used by SSTEDC. Computes one Newton step in solution of the secular equation.</p> <h2>Function Documentation</h2> <h3>subroutine dlaed6 (integer kniter, logical orgati, double precision rho, double precision, dimension( 3 ) d, double precision, dimension( 3 ) z, double precision finit, double precision tau, integer info)</h3>
<p><b>DLAED6</b> used by DSTEDC. Computes one Newton step in solution of the secular equation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAED6 computes the positive or negative root (closest to the origin)
!&gt; of
!&gt;                  z(1)        z(2)        z(3)
!&gt; f(x) =   rho + --------- + ---------- + ---------
!&gt;                 d(1)-x      d(2)-x      d(3)-x
!&gt;
!&gt; It is assumed that
!&gt;
!&gt;       if ORGATI = .true. the root is between d(2) and d(3);
!&gt;       otherwise it is between d(1) and d(2)
!&gt;
!&gt; This routine will be called by DLAED4 when necessary. In most cases,
!&gt; the root sought is the smallest in magnitude, though it might not be
!&gt; in some extremely rare situations.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>KNITER</i></p>
<pre>!&gt;          KNITER is INTEGER
!&gt;               Refer to DLAED4 for its significance.
!&gt; </pre>
<p><i>ORGATI</i></p>

<pre>!&gt;          ORGATI is LOGICAL
!&gt;               If ORGATI is true, the needed root is between d(2) and
!&gt;               d(3); otherwise it is between d(1) and d(2).  See
!&gt;               DLAED4 for further details.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is DOUBLE PRECISION
!&gt;               Refer to the equation f(x) above.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (3)
!&gt;               D satisfies d(1) &lt; d(2) &lt; d(3).
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (3)
!&gt;               Each of the elements in z must be positive.
!&gt; </pre>
<p><i>FINIT</i></p>

<pre>!&gt;          FINIT is DOUBLE PRECISION
!&gt;               The value of f at 0. It is more accurate than the one
!&gt;               evaluated inside this routine (if someone wants to do
!&gt;               so).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION
!&gt;               The root of the equation f(x).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;               = 0: successful exit
!&gt;               &gt; 0: if INFO = 1, failure to converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  10/02/03: This version has a few statements commented out for thread
!&gt;  safety (machine parameters are computed on each entry). SJH.
!&gt;
!&gt;  05/10/06: Modified from a new version of Ren-Cang Li, use
!&gt;     Gragg-Thornton-Warner cubic convergent scheme for better stability.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaed6 (integer kniter, logical orgati, real rho, real, dimension( 3 ) d, real, dimension( 3 ) z, real finit, real tau, integer info)</h3>
<p><b>SLAED6</b> used by SSTEDC. Computes one Newton step in solution of the secular equation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAED6 computes the positive or negative root (closest to the origin)
!&gt; of
!&gt;                  z(1)        z(2)        z(3)
!&gt; f(x) =   rho + --------- + ---------- + ---------
!&gt;                 d(1)-x      d(2)-x      d(3)-x
!&gt;
!&gt; It is assumed that
!&gt;
!&gt;       if ORGATI = .true. the root is between d(2) and d(3);
!&gt;       otherwise it is between d(1) and d(2)
!&gt;
!&gt; This routine will be called by SLAED4 when necessary. In most cases,
!&gt; the root sought is the smallest in magnitude, though it might not be
!&gt; in some extremely rare situations.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>KNITER</i></p>
<pre>!&gt;          KNITER is INTEGER
!&gt;               Refer to SLAED4 for its significance.
!&gt; </pre>
<p><i>ORGATI</i></p>

<pre>!&gt;          ORGATI is LOGICAL
!&gt;               If ORGATI is true, the needed root is between d(2) and
!&gt;               d(3); otherwise it is between d(1) and d(2).  See
!&gt;               SLAED4 for further details.
!&gt; </pre>
<p><i>RHO</i></p>

<pre>!&gt;          RHO is REAL
!&gt;               Refer to the equation f(x) above.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (3)
!&gt;               D satisfies d(1) &lt; d(2) &lt; d(3).
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (3)
!&gt;               Each of the elements in z must be positive.
!&gt; </pre>
<p><i>FINIT</i></p>

<pre>!&gt;          FINIT is REAL
!&gt;               The value of f at 0. It is more accurate than the one
!&gt;               evaluated inside this routine (if someone wants to do
!&gt;               so).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL
!&gt;               The root of the equation f(x).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;               = 0: successful exit
!&gt;               &gt; 0: if INFO = 1, failure to converge
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  10/02/03: This version has a few statements commented out for thread
!&gt;  safety (machine parameters are computed on each entry). SJH.
!&gt;
!&gt;  05/10/06: Modified from a new version of Ren-Cang Li, use
!&gt;     Gragg-Thornton-Warner cubic convergent scheme for better stability.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
