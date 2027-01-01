---
title: "lasrt(3)"
name: "lasrt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasrt/"
description: "lasrt – lasrt: sort vector"
---

<p>lasrt – lasrt: sort vector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasrt (id, n, d, info) DLASRT sorts numbers in increasing or decreasing order. subroutine slasrt (id, n, d, info) SLASRT sorts numbers in increasing or decreasing order.</p> <h2>Function Documentation</h2> <h3>subroutine dlasrt (character id, integer n, double precision, dimension( * ) d, integer info)</h3>
<p><b>DLASRT</b> sorts numbers in increasing or decreasing order.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Sort the numbers in D in increasing order (if ID = 'I') or
!&gt; in decreasing order (if ID = 'D' ).
!&gt;
!&gt; Use Quick Sort, reverting to Insertion sort on arrays of
!&gt; size &lt;= 20. Dimension of STACK limits N to about 2**32.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ID</i></p>
<pre>!&gt;          ID is CHARACTER*1
!&gt;          = 'I': sort D in increasing order;
!&gt;          = 'D': sort D in decreasing order.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The length of the array D.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the array to be sorted.
!&gt;          On exit, D has been sorted into increasing order
!&gt;          (D(1) &lt;= ... &lt;= D(N) ) or into decreasing order
!&gt;          (D(1) &gt;= ... &gt;= D(N) ), depending on ID.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasrt (character id, integer n, real, dimension( * ) d, integer info)</h3>
<p><b>SLASRT</b> sorts numbers in increasing or decreasing order.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Sort the numbers in D in increasing order (if ID = 'I') or
!&gt; in decreasing order (if ID = 'D' ).
!&gt;
!&gt; Use Quick Sort, reverting to Insertion sort on arrays of
!&gt; size &lt;= 20. Dimension of STACK limits N to about 2**32.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ID</i></p>
<pre>!&gt;          ID is CHARACTER*1
!&gt;          = 'I': sort D in increasing order;
!&gt;          = 'D': sort D in decreasing order.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The length of the array D.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the array to be sorted.
!&gt;          On exit, D has been sorted into increasing order
!&gt;          (D(1) &lt;= ... &lt;= D(N) ) or into decreasing order
!&gt;          (D(1) &gt;= ... &gt;= D(N) ), depending on ID.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
