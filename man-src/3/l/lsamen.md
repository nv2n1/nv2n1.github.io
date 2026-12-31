---

title: "lsamen(3)"
name: "lsamen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lsamen/"
description: "lsamen – lsamen: string comparison"
---

<p>lsamen – lsamen: string comparison</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>logical function lsamen (n, ca, cb) LSAMEN</p> <h2>Function Documentation</h2> <h3>logical function lsamen (integer n, character*( * ) ca, character*( * ) cb)</h3>
<p><b>LSAMEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; LSAMEN  tests if the first N letters of CA are the same as the
!&gt; first N letters of CB, regardless of case.
!&gt; LSAMEN returns .TRUE. if CA and CB are equivalent except for case
!&gt; and .FALSE. otherwise.  LSAMEN also returns .FALSE. if LEN( CA )
!&gt; or LEN( CB ) is less than N.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of characters in CA and CB to be compared.
!&gt; </pre>
<p><i>CA</i></p>

<pre>!&gt;          CA is CHARACTER*(*)
!&gt; </pre>
<p><i>CB</i></p>

<pre>!&gt;          CB is CHARACTER*(*)
!&gt;          CA and CB specify two character strings of length at least N.
!&gt;          Only the first N characters of each string will be accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
