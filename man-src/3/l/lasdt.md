---
title: "lasdt(3)"
name: "lasdt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasdt/"
description: "lasdt – lasdt: D&C step: tree"
---

<p>lasdt – lasdt: D&amp;C step: tree</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasdt (n, lvl, nd, inode, ndiml, ndimr, msub) DLASDT creates a tree of subproblems for bidiagonal divide and conquer. Used by sbdsdc. subroutine slasdt (n, lvl, nd, inode, ndiml, ndimr, msub) SLASDT creates a tree of subproblems for bidiagonal divide and conquer. Used by sbdsdc.</p> <h2>Function Documentation</h2> <h3>subroutine dlasdt (integer n, integer lvl, integer nd, integer, dimension( * ) inode, integer, dimension( * ) ndiml, integer, dimension( * ) ndimr, integer msub)</h3>
<p><b>DLASDT</b> creates a tree of subproblems for bidiagonal divide and conquer. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASDT creates a tree of subproblems for bidiagonal divide and
!&gt; conquer.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          On entry, the number of diagonal elements of the
!&gt;          bidiagonal matrix.
!&gt; </pre>
<p><i>LVL</i></p>

<pre>!&gt;          LVL is INTEGER
!&gt;          On exit, the number of levels on the computation tree.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          On exit, the number of nodes on the tree.
!&gt; </pre>
<p><i>INODE</i></p>

<pre>!&gt;          INODE is INTEGER array, dimension ( N )
!&gt;          On exit, centers of subproblems.
!&gt; </pre>
<p><i>NDIML</i></p>

<pre>!&gt;          NDIML is INTEGER array, dimension ( N )
!&gt;          On exit, row dimensions of left children.
!&gt; </pre>
<p><i>NDIMR</i></p>

<pre>!&gt;          NDIMR is INTEGER array, dimension ( N )
!&gt;          On exit, row dimensions of right children.
!&gt; </pre>
<p><i>MSUB</i></p>

<pre>!&gt;          MSUB is INTEGER
!&gt;          On entry, the maximum row dimension each subproblem at the
!&gt;          bottom of the tree can be of.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slasdt (integer n, integer lvl, integer nd, integer, dimension( * ) inode, integer, dimension( * ) ndiml, integer, dimension( * ) ndimr, integer msub)</h3>
<p><b>SLASDT</b> creates a tree of subproblems for bidiagonal divide and conquer. Used by sbdsdc.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASDT creates a tree of subproblems for bidiagonal divide and
!&gt; conquer.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          On entry, the number of diagonal elements of the
!&gt;          bidiagonal matrix.
!&gt; </pre>
<p><i>LVL</i></p>

<pre>!&gt;          LVL is INTEGER
!&gt;          On exit, the number of levels on the computation tree.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          On exit, the number of nodes on the tree.
!&gt; </pre>
<p><i>INODE</i></p>

<pre>!&gt;          INODE is INTEGER array, dimension ( N )
!&gt;          On exit, centers of subproblems.
!&gt; </pre>
<p><i>NDIML</i></p>

<pre>!&gt;          NDIML is INTEGER array, dimension ( N )
!&gt;          On exit, row dimensions of left children.
!&gt; </pre>
<p><i>NDIMR</i></p>

<pre>!&gt;          NDIMR is INTEGER array, dimension ( N )
!&gt;          On exit, row dimensions of right children.
!&gt; </pre>
<p><i>MSUB</i></p>

<pre>!&gt;          MSUB is INTEGER
!&gt;          On entry, the maximum row dimension each subproblem at the
!&gt;          bottom of the tree can be of.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
