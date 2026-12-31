---

title: "ilauplo(3)"
name: "ilauplo"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilauplo/"
description: "ilauplo – ilauplo: uplo string to BLAST const"
---

<p>ilauplo – ilauplo: uplo string to BLAST const</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilauplo (uplo) ILAUPLO</p> <h2>Function Documentation</h2> <h3>integer function ilauplo (character uplo)</h3>
<p><b>ILAUPLO</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine translated from a character string specifying a
!&gt; upper- or lower-triangular matrix to the relevant BLAST-specified
!&gt; integer constant.
!&gt;
!&gt; ILAUPLO returns an INTEGER.  If ILAUPLO &lt; 0, then the input is not
!&gt; a character indicating an upper- or lower-triangular matrix.
!&gt; Otherwise ILAUPLO returns the constant value corresponding to UPLO.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
