---
title: "labad(3)"
name: "labad"
section: "3"
letter: "l"
url: "/docs/linux/man/3-labad/"
description: "labad – labad: over/underflow on obsolete pre-IEEE machines"
---

<p>labad – labad: over/underflow on obsolete pre-IEEE machines</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlabad (small, large) DLABAD subroutine slabad (small, large) SLABAD</p> <h2>Function Documentation</h2> <h3>subroutine dlabad (double precision small, double precision large)</h3>
<p><b>DLABAD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLABAD is a no-op and kept for compatibility reasons. It used
!&gt; to correct the overflow/underflow behavior of machines that
!&gt; are not IEEE-754 compliant.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SMALL</i></p>
<pre>!&gt;          SMALL is DOUBLE PRECISION
!&gt;          On entry, the underflow threshold as computed by DLAMCH.
!&gt;          On exit, the unchanged value SMALL.
!&gt; </pre>
<p><i>LARGE</i></p>

<pre>!&gt;          LARGE is DOUBLE PRECISION
!&gt;          On entry, the overflow threshold as computed by DLAMCH.
!&gt;          On exit, the unchanged value LARGE.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slabad (real small, real large)</h3>
<p><b>SLABAD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLABAD is a no-op and kept for compatibility reasons. It used
!&gt; to correct the overflow/underflow behavior of machines that
!&gt; are not IEEE-754 compliant.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SMALL</i></p>
<pre>!&gt;          SMALL is REAL
!&gt;          On entry, the underflow threshold as computed by SLAMCH.
!&gt;          On exit, the unchanged value SMALL.
!&gt; </pre>
<p><i>LARGE</i></p>

<pre>!&gt;          LARGE is REAL
!&gt;          On entry, the overflow threshold as computed by SLAMCH.
!&gt;          On exit, the unchanged value LARGE.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
