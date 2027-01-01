---
title: "lamrg(3)"
name: "lamrg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lamrg/"
description: "lamrg – lamrg: permutation to merge 2 sorted lists"
---

<p>lamrg – lamrg: permutation to merge 2 sorted lists</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlamrg (n1, n2, a, dtrd1, dtrd2, index) DLAMRG creates a permutation list to merge the entries of two independently sorted sets into a single set sorted in ascending order. subroutine slamrg (n1, n2, a, strd1, strd2, index) SLAMRG creates a permutation list to merge the entries of two independently sorted sets into a single set sorted in ascending order.</p> <h2>Function Documentation</h2> <h3>subroutine dlamrg (integer n1, integer n2, double precision, dimension( * ) a, integer dtrd1, integer dtrd2, integer, dimension( * ) index)</h3>
<p><b>DLAMRG</b> creates a permutation list to merge the entries of two independently sorted sets into a single set sorted in ascending order.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAMRG will create a permutation list which will merge the elements
!&gt; of A (which is composed of two independently sorted sets) into a
!&gt; single set which is sorted in ascending order.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N1</i></p>
<pre>!&gt;          N1 is INTEGER
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;         These arguments contain the respective lengths of the two
!&gt;         sorted lists to be merged.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (N1+N2)
!&gt;         The first N1 elements of A contain a list of numbers which
!&gt;         are sorted in either ascending or descending order.  Likewise
!&gt;         for the final N2 elements.
!&gt; </pre>
<p><i>DTRD1</i></p>

<pre>!&gt;          DTRD1 is INTEGER
!&gt; </pre>
<p><i>DTRD2</i></p>

<pre>!&gt;          DTRD2 is INTEGER
!&gt;         These are the strides to be taken through the array A.
!&gt;         Allowable strides are 1 and -1.  They indicate whether a
!&gt;         subset of A is sorted in ascending (DTRDx = 1) or descending
!&gt;         (DTRDx = -1) order.
!&gt; </pre>
<p><i>INDEX</i></p>

<pre>!&gt;          INDEX is INTEGER array, dimension (N1+N2)
!&gt;         On exit this array will contain a permutation such that
!&gt;         if B( I ) = A( INDEX( I ) ) for I=1,N1+N2, then B will be
!&gt;         sorted in ascending order.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slamrg (integer n1, integer n2, real, dimension( * ) a, integer strd1, integer strd2, integer, dimension( * ) index)</h3>
<p><b>SLAMRG</b> creates a permutation list to merge the entries of two independently sorted sets into a single set sorted in ascending order.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAMRG will create a permutation list which will merge the elements
!&gt; of A (which is composed of two independently sorted sets) into a
!&gt; single set which is sorted in ascending order.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N1</i></p>
<pre>!&gt;          N1 is INTEGER
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;         These arguments contain the respective lengths of the two
!&gt;         sorted lists to be merged.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (N1+N2)
!&gt;         The first N1 elements of A contain a list of numbers which
!&gt;         are sorted in either ascending or descending order.  Likewise
!&gt;         for the final N2 elements.
!&gt; </pre>
<p><i>STRD1</i></p>

<pre>!&gt;          STRD1 is INTEGER
!&gt; </pre>
<p><i>STRD2</i></p>

<pre>!&gt;          STRD2 is INTEGER
!&gt;         These are the strides to be taken through the array A.
!&gt;         Allowable strides are 1 and -1.  They indicate whether a
!&gt;         subset of A is sorted in ascending (STRDx = 1) or descending
!&gt;         (STRDx = -1) order.
!&gt; </pre>
<p><i>INDEX</i></p>

<pre>!&gt;          INDEX is INTEGER array, dimension (N1+N2)
!&gt;         On exit this array will contain a permutation such that
!&gt;         if B( I ) = A( INDEX( I ) ) for I=1,N1+N2, then B will be
!&gt;         sorted in ascending order.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
