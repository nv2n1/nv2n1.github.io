---
title: "larmm(3)"
name: "larmm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larmm/"
description: "larmm – larmm: scale factor to avoid overflow, step in latrs"
---

<p>larmm – larmm: scale factor to avoid overflow, step in latrs</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function dlarmm (anorm, bnorm, cnorm) DLARMM real function slarmm (anorm, bnorm, cnorm) SLARMM</p> <h2>Function Documentation</h2> <h3>double precision function dlarmm (double precision anorm, double precision bnorm, double precision cnorm)</h3>
<p><b>DLARMM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARMM returns a factor s in (0, 1] such that the linear updates
!&gt;
!&gt;    (s * C) - A * (s * B)  and  (s * C) - (s * A) * B
!&gt;
!&gt; cannot overflow, where A, B, and C are matrices of conforming
!&gt; dimensions.
!&gt;
!&gt; This is an auxiliary routine so there is no argument checking.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ANORM</i></p>
<pre>!&gt;          ANORM is DOUBLE PRECISION
!&gt;          The infinity norm of A. ANORM &gt;= 0.
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>BNORM</i></p>

<pre>!&gt;          BNORM is DOUBLE PRECISION
!&gt;          The infinity norm of B. BNORM &gt;= 0.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is DOUBLE PRECISION
!&gt;          The infinity norm of C. CNORM &gt;= 0.
!&gt; </pre>
<p> <br/> References: C. C. Kjelgaard Mikkelsen and L. Karlsson, Blocked Algorithms for Robust Solution of Triangular Linear Systems. In: International Conference on Parallel Processing and Applied Mathematics, pages 68--78. Springer, 2017.</p> <h3>real function slarmm (real anorm, real bnorm, real cnorm)</h3>
<p><b>SLARMM</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARMM returns a factor s in (0, 1] such that the linear updates
!&gt;
!&gt;    (s * C) - A * (s * B)  and  (s * C) - (s * A) * B
!&gt;
!&gt; cannot overflow, where A, B, and C are matrices of conforming
!&gt; dimensions.
!&gt;
!&gt; This is an auxiliary routine so there is no argument checking.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ANORM</i></p>
<pre>!&gt;          ANORM is REAL
!&gt;          The infinity norm of A. ANORM &gt;= 0.
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>BNORM</i></p>

<pre>!&gt;          BNORM is REAL
!&gt;          The infinity norm of B. BNORM &gt;= 0.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is REAL
!&gt;          The infinity norm of C. CNORM &gt;= 0.
!&gt; </pre>
<p> <br/> References: C. C. Kjelgaard Mikkelsen and L. Karlsson, Blocked Algorithms for Robust Solution of Triangular Linear Systems. In: International Conference on Parallel Processing and Applied Mathematics, pages 68--78. Springer, 2017.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
