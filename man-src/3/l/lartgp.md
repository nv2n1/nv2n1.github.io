---
title: "lartgp(3)"
name: "lartgp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lartgp/"
description: "lartgp – lartgp: generate plane rotation, more accurate than BLAS rot"
---

<p>lartgp – lartgp: generate plane rotation, more accurate than BLAS rot</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlartgp (f, g, cs, sn, r) DLARTGP generates a plane rotation so that the diagonal is nonnegative. subroutine slartgp (f, g, cs, sn, r) SLARTGP generates a plane rotation so that the diagonal is nonnegative.</p> <h2>Function Documentation</h2> <h3>subroutine dlartgp (double precision f, double precision g, double precision cs, double precision sn, double precision r)</h3>
<p><b>DLARTGP</b> generates a plane rotation so that the diagonal is nonnegative.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARTGP generates a plane rotation so that
!&gt;
!&gt;    [  CS  SN  ]  .  [ F ]  =  [ R ]   where CS**2 + SN**2 = 1.
!&gt;    [ -SN  CS  ]     [ G ]     [ 0 ]
!&gt;
!&gt; This is a slower, more accurate version of the Level 1 BLAS routine DROTG,
!&gt; with the following other differences:
!&gt;    F and G are unchanged on return.
!&gt;    If G=0, then CS=(+/-)1 and SN=0.
!&gt;    If F=0 and (G .ne. 0), then CS=0 and SN=(+/-)1.
!&gt;
!&gt; The sign is chosen so that R &gt;= 0.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is DOUBLE PRECISION
!&gt;          The first component of vector to be rotated.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is DOUBLE PRECISION
!&gt;          The second component of vector to be rotated.
!&gt; </pre>
<p><i>CS</i></p>

<pre>!&gt;          CS is DOUBLE PRECISION
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>SN</i></p>

<pre>!&gt;          SN is DOUBLE PRECISION
!&gt;          The sine of the rotation.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION
!&gt;          The nonzero component of the rotated vector.
!&gt;
!&gt;  This version has a few statements commented out for thread safety
!&gt;  (machine parameters are computed on each entry). 10 feb 03, SJH.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slartgp (real f, real g, real cs, real sn, real r)</h3>
<p><b>SLARTGP</b> generates a plane rotation so that the diagonal is nonnegative.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARTGP generates a plane rotation so that
!&gt;
!&gt;    [  CS  SN  ]  .  [ F ]  =  [ R ]   where CS**2 + SN**2 = 1.
!&gt;    [ -SN  CS  ]     [ G ]     [ 0 ]
!&gt;
!&gt; This is a slower, more accurate version of the Level 1 BLAS routine SROTG,
!&gt; with the following other differences:
!&gt;    F and G are unchanged on return.
!&gt;    If G=0, then CS=(+/-)1 and SN=0.
!&gt;    If F=0 and (G .ne. 0), then CS=0 and SN=(+/-)1.
!&gt;
!&gt; The sign is chosen so that R &gt;= 0.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is REAL
!&gt;          The first component of vector to be rotated.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL
!&gt;          The second component of vector to be rotated.
!&gt; </pre>
<p><i>CS</i></p>

<pre>!&gt;          CS is REAL
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>SN</i></p>

<pre>!&gt;          SN is REAL
!&gt;          The sine of the rotation.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL
!&gt;          The nonzero component of the rotated vector.
!&gt;
!&gt;  This version has a few statements commented out for thread safety
!&gt;  (machine parameters are computed on each entry). 10 feb 03, SJH.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
