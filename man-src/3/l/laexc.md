---
title: "laexc(3)"
name: "laexc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laexc/"
description: "laexc – laexc: reorder Schur form"
---

<p>laexc – laexc: reorder Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaexc (wantq, n, t, ldt, q, ldq, j1, n1, n2, work, info) DLAEXC swaps adjacent diagonal blocks of a real upper quasi-triangular matrix in Schur canonical form, by an orthogonal similarity transformation. subroutine slaexc (wantq, n, t, ldt, q, ldq, j1, n1, n2, work, info) SLAEXC swaps adjacent diagonal blocks of a real upper quasi-triangular matrix in Schur canonical form, by an orthogonal similarity transformation.</p> <h2>Function Documentation</h2> <h3>subroutine dlaexc (logical wantq, integer n, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldq, * ) q, integer ldq, integer j1, integer n1, integer n2, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLAEXC</b> swaps adjacent diagonal blocks of a real upper quasi-triangular matrix in Schur canonical form, by an orthogonal similarity transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAEXC swaps adjacent diagonal blocks T11 and T22 of order 1 or 2 in
!&gt; an upper quasi-triangular matrix T by an orthogonal similarity
!&gt; transformation.
!&gt;
!&gt; T must be in Schur canonical form, that is, block upper triangular
!&gt; with 1-by-1 and 2-by-2 diagonal blocks; each 2-by-2 diagonal block
!&gt; has its diagonal elements equal and its off-diagonal elements of
!&gt; opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTQ</i></p>
<pre>!&gt;          WANTQ is LOGICAL
!&gt;          = .TRUE. : accumulate the transformation in the matrix Q;
!&gt;          = .FALSE.: do not accumulate the transformation.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          On entry, the upper quasi-triangular matrix T, in Schur
!&gt;          canonical form.
!&gt;          On exit, the updated matrix T, again in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ is .TRUE., the orthogonal matrix Q.
!&gt;          On exit, if WANTQ is .TRUE., the updated matrix Q.
!&gt;          If WANTQ is .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1; and if WANTQ is .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The index of the first row of the first block T11.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          The order of the first block T11. N1 = 0, 1 or 2.
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;          The order of the second block T22. N2 = 0, 1 or 2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          = 1: the transformed matrix T would be too far from Schur
!&gt;               form; the blocks are not swapped and T and Q are
!&gt;               unchanged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaexc (logical wantq, integer n, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldq, * ) q, integer ldq, integer j1, integer n1, integer n2, real, dimension( * ) work, integer info)</h3>
<p><b>SLAEXC</b> swaps adjacent diagonal blocks of a real upper quasi-triangular matrix in Schur canonical form, by an orthogonal similarity transformation.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAEXC swaps adjacent diagonal blocks T11 and T22 of order 1 or 2 in
!&gt; an upper quasi-triangular matrix T by an orthogonal similarity
!&gt; transformation.
!&gt;
!&gt; T must be in Schur canonical form, that is, block upper triangular
!&gt; with 1-by-1 and 2-by-2 diagonal blocks; each 2-by-2 diagonal block
!&gt; has its diagonal elements equal and its off-diagonal elements of
!&gt; opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTQ</i></p>
<pre>!&gt;          WANTQ is LOGICAL
!&gt;          = .TRUE. : accumulate the transformation in the matrix Q;
!&gt;          = .FALSE.: do not accumulate the transformation.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          On entry, the upper quasi-triangular matrix T, in Schur
!&gt;          canonical form.
!&gt;          On exit, the updated matrix T, again in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if WANTQ is .TRUE., the orthogonal matrix Q.
!&gt;          On exit, if WANTQ is .TRUE., the updated matrix Q.
!&gt;          If WANTQ is .FALSE., Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1; and if WANTQ is .TRUE., LDQ &gt;= N.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The index of the first row of the first block T11.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt;          The order of the first block T11. N1 = 0, 1 or 2.
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt;          The order of the second block T22. N2 = 0, 1 or 2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          = 1: the transformed matrix T would be too far from Schur
!&gt;               form; the blocks are not swapped and T and Q are
!&gt;               unchanged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
