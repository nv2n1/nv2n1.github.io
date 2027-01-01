---
title: "laeda(3)"
name: "laeda"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laeda/"
description: "laeda – laeda: D&C step: z vector"
---

<p>laeda – laeda: D&amp;C step: z vector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaeda (n, tlvls, curlvl, curpbm, prmptr, perm, givptr, givcol, givnum, q, qptr, z, ztemp, info) DLAEDA used by DSTEDC. Computes the Z vector determining the rank-one modification of the diagonal matrix. Used when the original matrix is dense. subroutine slaeda (n, tlvls, curlvl, curpbm, prmptr, perm, givptr, givcol, givnum, q, qptr, z, ztemp, info) SLAEDA used by SSTEDC. Computes the Z vector determining the rank-one modification of the diagonal matrix. Used when the original matrix is dense.</p> <h2>Function Documentation</h2> <h3>subroutine dlaeda (integer n, integer tlvls, integer curlvl, integer curpbm, integer, dimension( * ) prmptr, integer, dimension( * ) perm, integer, dimension( * ) givptr, integer, dimension( 2, * ) givcol, double precision, dimension( 2, * ) givnum, double precision, dimension( * ) q, integer, dimension( * ) qptr, double precision, dimension( * ) z, double precision, dimension( * ) ztemp, integer info)</h3>
<p><b>DLAEDA</b> used by DSTEDC. Computes the Z vector determining the rank-one modification of the diagonal matrix. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAEDA computes the Z vector corresponding to the merge step in the
!&gt; CURLVLth step of the merge process with TLVLS steps for the CURPBMth
!&gt; problem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>TLVLS</i></p>

<pre>!&gt;          TLVLS is INTEGER
!&gt;         The total number of merging levels in the overall divide and
!&gt;         conquer tree.
!&gt; </pre>
<p><i>CURLVL</i></p>

<pre>!&gt;          CURLVL is INTEGER
!&gt;         The current level in the overall merge routine,
!&gt;         0 &lt;= curlvl &lt;= tlvls.
!&gt; </pre>
<p><i>CURPBM</i></p>

<pre>!&gt;          CURPBM is INTEGER
!&gt;         The current problem in the current level in the overall
!&gt;         merge routine (counting from upper left to lower right).
!&gt; </pre>
<p><i>PRMPTR</i></p>

<pre>!&gt;          PRMPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in PERM a
!&gt;         level's permutation is stored.  PRMPTR(i+1) - PRMPTR(i)
!&gt;         indicates the size of the permutation and incidentally the
!&gt;         size of the full, non-deflated problem.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N lg N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in GIVCOL a
!&gt;         level's Givens rotations are stored.  GIVPTR(i+1) - GIVPTR(i)
!&gt;         indicates the number of Givens rotations.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N lg N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is DOUBLE PRECISION array, dimension (2, N lg N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (N**2)
!&gt;         Contains the square eigenblocks from previous levels, the
!&gt;         starting positions for blocks are given by QPTR.
!&gt; </pre>
<p><i>QPTR</i></p>

<pre>!&gt;          QPTR is INTEGER array, dimension (N+2)
!&gt;         Contains a list of pointers which indicate where in Q an
!&gt;         eigenblock is stored.  SQRT( QPTR(i+1) - QPTR(i) ) indicates
!&gt;         the size of the block.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (N)
!&gt;         On output this vector contains the updating vector (the last
!&gt;         row of the first sub-eigenvector matrix and the first row of
!&gt;         the second sub-eigenvector matrix).
!&gt; </pre>
<p><i>ZTEMP</i></p>

<pre>!&gt;          ZTEMP is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h3>subroutine slaeda (integer n, integer tlvls, integer curlvl, integer curpbm, integer, dimension( * ) prmptr, integer, dimension( * ) perm, integer, dimension( * ) givptr, integer, dimension( 2, * ) givcol, real, dimension( 2, * ) givnum, real, dimension( * ) q, integer, dimension( * ) qptr, real, dimension( * ) z, real, dimension( * ) ztemp, integer info)</h3>
<p><b>SLAEDA</b> used by SSTEDC. Computes the Z vector determining the rank-one modification of the diagonal matrix. Used when the original matrix is dense.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAEDA computes the Z vector corresponding to the merge step in the
!&gt; CURLVLth step of the merge process with TLVLS steps for the CURPBMth
!&gt; problem.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the symmetric tridiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>TLVLS</i></p>

<pre>!&gt;          TLVLS is INTEGER
!&gt;         The total number of merging levels in the overall divide and
!&gt;         conquer tree.
!&gt; </pre>
<p><i>CURLVL</i></p>

<pre>!&gt;          CURLVL is INTEGER
!&gt;         The current level in the overall merge routine,
!&gt;         0 &lt;= curlvl &lt;= tlvls.
!&gt; </pre>
<p><i>CURPBM</i></p>

<pre>!&gt;          CURPBM is INTEGER
!&gt;         The current problem in the current level in the overall
!&gt;         merge routine (counting from upper left to lower right).
!&gt; </pre>
<p><i>PRMPTR</i></p>

<pre>!&gt;          PRMPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in PERM a
!&gt;         level's permutation is stored.  PRMPTR(i+1) - PRMPTR(i)
!&gt;         indicates the size of the permutation and incidentally the
!&gt;         size of the full, non-deflated problem.
!&gt; </pre>
<p><i>PERM</i></p>

<pre>!&gt;          PERM is INTEGER array, dimension (N lg N)
!&gt;         Contains the permutations (from deflation and sorting) to be
!&gt;         applied to each eigenblock.
!&gt; </pre>
<p><i>GIVPTR</i></p>

<pre>!&gt;          GIVPTR is INTEGER array, dimension (N lg N)
!&gt;         Contains a list of pointers which indicate where in GIVCOL a
!&gt;         level's Givens rotations are stored.  GIVPTR(i+1) - GIVPTR(i)
!&gt;         indicates the number of Givens rotations.
!&gt; </pre>
<p><i>GIVCOL</i></p>

<pre>!&gt;          GIVCOL is INTEGER array, dimension (2, N lg N)
!&gt;         Each pair of numbers indicates a pair of columns to take place
!&gt;         in a Givens rotation.
!&gt; </pre>
<p><i>GIVNUM</i></p>

<pre>!&gt;          GIVNUM is REAL array, dimension (2, N lg N)
!&gt;         Each number indicates the S value to be used in the
!&gt;         corresponding Givens rotation.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (N**2)
!&gt;         Contains the square eigenblocks from previous levels, the
!&gt;         starting positions for blocks are given by QPTR.
!&gt; </pre>
<p><i>QPTR</i></p>

<pre>!&gt;          QPTR is INTEGER array, dimension (N+2)
!&gt;         Contains a list of pointers which indicate where in Q an
!&gt;         eigenblock is stored.  SQRT( QPTR(i+1) - QPTR(i) ) indicates
!&gt;         the size of the block.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (N)
!&gt;         On output this vector contains the updating vector (the last
!&gt;         row of the first sub-eigenvector matrix and the first row of
!&gt;         the second sub-eigenvector matrix).
!&gt; </pre>
<p><i>ZTEMP</i></p>

<pre>!&gt;          ZTEMP is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Jeff Rutter, Computer Science Division, University of California at Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
