---

title: "xerbla(3)"
name: "xerbla"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xerbla/"
description: "xerbla – xerbla: error reporting"
---

<p>xerbla – xerbla: error reporting</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine xerbla (srname, info) XERBLA</p> <h2>Function Documentation</h2> <h3>subroutine xerbla (character*(*) srname, integer info)</h3>
<p><b>XERBLA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; XERBLA  is an error handler for the LAPACK routines.
!&gt; It is called by an LAPACK routine if an input parameter has an
!&gt; invalid value.  A message is printed and execution stops.
!&gt;
!&gt; Installers may consider modifying the STOP statement in order to
!&gt; call system-specific exception-handling facilities.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SRNAME</i></p>
<pre>!&gt;          SRNAME is CHARACTER*(*)
!&gt;          The name of the routine which called XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          The position of the invalid parameter in the parameter list
!&gt;          of the calling routine.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
