---

title: "ilaprec(3)"
name: "ilaprec"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilaprec/"
description: "ilaprec – ilaprec: precision string to BLAST const"
---

<p>ilaprec – ilaprec: precision string to BLAST const</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilaprec (prec) ILAPREC</p> <h2>Function Documentation</h2> <h3>integer function ilaprec (character prec)</h3>
<p><b>ILAPREC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine translated from a character string specifying an
!&gt; intermediate precision to the relevant BLAST-specified integer
!&gt; constant.
!&gt;
!&gt; ILAPREC returns an INTEGER.  If ILAPREC &lt; 0, then the input is not a
!&gt; character indicating a supported intermediate precision.  Otherwise
!&gt; ILAPREC returns the constant value corresponding to PREC.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
