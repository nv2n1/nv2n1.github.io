---

title: "xerbla_array(3)"
name: "xerbla_array"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xerbla_array/"
description: "xerbla_array – xerbla_array: error reporting, callable from C"
---

<p>xerbla_array – xerbla_array: error reporting, callable from C</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine xerbla_array (srname_array, srname_len, info) XERBLA_ARRAY</p> <h2>Function Documentation</h2> <h3>subroutine xerbla_array (character(1), dimension(srname_len) srname_array, integer srname_len, integer info)</h3>
<p><b>XERBLA_ARRAY</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; XERBLA_ARRAY assists other languages in calling XERBLA, the LAPACK
!&gt; and BLAS error handler.  Rather than taking a Fortran string argument
!&gt; as the function's name, XERBLA_ARRAY takes an array of single
!&gt; characters along with the array's length.  XERBLA_ARRAY then copies
!&gt; up to 32 characters of that array into a Fortran string and passes
!&gt; that to XERBLA.  If called with a non-positive SRNAME_LEN,
!&gt; XERBLA_ARRAY will call XERBLA with a string of all blank characters.
!&gt;
!&gt; Say some macro or other device makes XERBLA_ARRAY available to C99
!&gt; by a name lapack_xerbla and with a common Fortran calling convention.
!&gt; Then a C99 program could invoke XERBLA via:
!&gt;    {
!&gt;      int flen = strlen(__func__);
!&gt;      lapack_xerbla(__func__, &amp;flen, &amp;info);
!&gt;    }
!&gt;
!&gt; Providing XERBLA_ARRAY is not necessary for intercepting LAPACK
!&gt; errors.  XERBLA_ARRAY calls XERBLA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SRNAME_ARRAY</i></p>
<pre>!&gt;          SRNAME_ARRAY is CHARACTER(1) array, dimension (SRNAME_LEN)
!&gt;          The name of the routine which called XERBLA_ARRAY.
!&gt; </pre>
<p><i>SRNAME_LEN</i></p>

<pre>!&gt;          SRNAME_LEN is INTEGER
!&gt;          The length of the name in SRNAME_ARRAY.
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
