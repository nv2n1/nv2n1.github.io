---

title: "iladiag(3)"
name: "iladiag"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iladiag/"
description: "iladiag – iladiag: diag string to BLAST const"
---

<p>iladiag – iladiag: diag string to BLAST const</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function iladiag (diag) ILADIAG</p> <h2>Function Documentation</h2> <h3>integer function iladiag (character diag)</h3>
<p><b>ILADIAG</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine translated from a character string specifying if a
!&gt; matrix has unit diagonal or not to the relevant BLAST-specified
!&gt; integer constant.
!&gt;
!&gt; ILADIAG returns an INTEGER.  If ILADIAG &lt; 0, then the input is not a
!&gt; character indicating a unit or non-unit diagonal.  Otherwise ILADIAG
!&gt; returns the constant value corresponding to DIAG.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
