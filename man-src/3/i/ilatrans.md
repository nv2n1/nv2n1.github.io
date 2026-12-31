---

title: "ilatrans(3)"
name: "ilatrans"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilatrans/"
description: "ilatrans – ilatrans: trans string to BLAST const"
---

<p>ilatrans – ilatrans: trans string to BLAST const</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilatrans (trans) ILATRANS</p> <h2>Function Documentation</h2> <h3>integer function ilatrans (character trans)</h3>
<p><b>ILATRANS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine translates from a character string specifying a
!&gt; transposition operation to the relevant BLAST-specified integer
!&gt; constant.
!&gt;
!&gt; ILATRANS returns an INTEGER.  If ILATRANS &lt; 0, then the input is not
!&gt; a character indicating a transposition operator.  Otherwise ILATRANS
!&gt; returns the constant value corresponding to TRANS.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
