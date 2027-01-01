---
title: "lamch(3)"
name: "lamch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lamch/"
description: "lamch – lamch: machine parameters"
---

<p>lamch – lamch: machine parameters</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function dlamch (cmach) DLAMCH real function slamch (cmach) SLAMCH</p> <h2>Function Documentation</h2> <h3>double precision function dlamch (character cmach)</h3>
<p><b>DLAMCH</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAMCH determines double precision machine parameters.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>CMACH</i></p>
<pre>!&gt;          CMACH is CHARACTER*1
!&gt;          Specifies the value to be returned by DLAMCH:
!&gt;          = 'E' or 'e',   DLAMCH := eps
!&gt;          = 'S' or 's ,   DLAMCH := sfmin
!&gt;          = 'B' or 'b',   DLAMCH := base
!&gt;          = 'P' or 'p',   DLAMCH := eps*base
!&gt;          = 'N' or 'n',   DLAMCH := t
!&gt;          = 'R' or 'r',   DLAMCH := rnd
!&gt;          = 'M' or 'm',   DLAMCH := emin
!&gt;          = 'U' or 'u',   DLAMCH := rmin
!&gt;          = 'L' or 'l',   DLAMCH := emax
!&gt;          = 'O' or 'o',   DLAMCH := rmax
!&gt;          where
!&gt;          eps   = relative machine precision
!&gt;          sfmin = safe minimum, such that 1/sfmin does not overflow
!&gt;          base  = base of the machine
!&gt;          prec  = eps*base
!&gt;          t     = number of (base) digits in the mantissa
!&gt;          rnd   = 1.0 when rounding occurs in addition, 0.0 otherwise
!&gt;          emin  = minimum exponent before (gradual) underflow
!&gt;          rmin  = underflow threshold - base**(emin-1)
!&gt;          emax  = largest exponent before overflow
!&gt;          rmax  = overflow threshold  - (base**emax)*(1-eps)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function slamch (character cmach)</h3>
<p><b>SLAMCH</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAMCH determines single precision machine parameters.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>CMACH</i></p>
<pre>!&gt;          CMACH is CHARACTER*1
!&gt;          Specifies the value to be returned by SLAMCH:
!&gt;          = 'E' or 'e',   SLAMCH := eps
!&gt;          = 'S' or 's ,   SLAMCH := sfmin
!&gt;          = 'B' or 'b',   SLAMCH := base
!&gt;          = 'P' or 'p',   SLAMCH := eps*base
!&gt;          = 'N' or 'n',   SLAMCH := t
!&gt;          = 'R' or 'r',   SLAMCH := rnd
!&gt;          = 'M' or 'm',   SLAMCH := emin
!&gt;          = 'U' or 'u',   SLAMCH := rmin
!&gt;          = 'L' or 'l',   SLAMCH := emax
!&gt;          = 'O' or 'o',   SLAMCH := rmax
!&gt;          where
!&gt;          eps   = relative machine precision
!&gt;          sfmin = safe minimum, such that 1/sfmin does not overflow
!&gt;          base  = base of the machine
!&gt;          prec  = eps*base
!&gt;          t     = number of (base) digits in the mantissa
!&gt;          rnd   = 1.0 when rounding occurs in addition, 0.0 otherwise
!&gt;          emin  = minimum exponent before (gradual) underflow
!&gt;          rmin  = underflow threshold - base**(emin-1)
!&gt;          emax  = largest exponent before overflow
!&gt;          rmax  = overflow threshold  - (base**emax)*(1-eps)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
