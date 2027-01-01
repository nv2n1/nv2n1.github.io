---
title: "lasq2(3)"
name: "lasq2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasq2/"
description: "lasq2 – lasq2: dqds step"
---

<p>lasq2 – lasq2: dqds step</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlasq2 (n, z, info) DLASQ2 computes all the eigenvalues of the symmetric positive definite tridiagonal matrix associated with the qd Array Z to high relative accuracy. Used by sbdsqr and sstegr. subroutine slasq2 (n, z, info) SLASQ2 computes all the eigenvalues of the symmetric positive definite tridiagonal matrix associated with the qd Array Z to high relative accuracy. Used by sbdsqr and sstegr.</p> <h2>Function Documentation</h2> <h3>subroutine dlasq2 (integer n, double precision, dimension( * ) z, integer info)</h3>
<p><b>DLASQ2</b> computes all the eigenvalues of the symmetric positive definite tridiagonal matrix associated with the qd Array Z to high relative accuracy. Used by sbdsqr and sstegr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASQ2 computes all the eigenvalues of the symmetric positive
!&gt; definite tridiagonal matrix associated with the qd array Z to high
!&gt; relative accuracy are computed to high relative accuracy, in the
!&gt; absence of denormalization, underflow and overflow.
!&gt;
!&gt; To see the relation of Z to the tridiagonal matrix, let L be a
!&gt; unit lower bidiagonal matrix with subdiagonals Z(2,4,6,,..) and
!&gt; let U be an upper bidiagonal matrix with 1's above and diagonal
!&gt; Z(1,3,5,,..). The tridiagonal is L*U or, if you prefer, the
!&gt; symmetric tridiagonal to which it is similar.
!&gt;
!&gt; Note : DLASQ2 defines a logical variable, IEEE, which is true
!&gt; on machines which follow ieee-754 floating-point standard in their
!&gt; handling of infinities and NaNs, and false otherwise. This variable
!&gt; is passed to DLASQ3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;        The number of rows and columns in the matrix. N &gt;= 0.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension ( 4*N )
!&gt;        On entry Z holds the qd array. On exit, entries 1 to N hold
!&gt;        the eigenvalues in decreasing order, Z( 2*N+1 ) holds the
!&gt;        trace, and Z( 2*N+2 ) holds the sum of the eigenvalues. If
!&gt;        N &gt; 2, then Z( 2*N+3 ) holds the iteration count, Z( 2*N+4 )
!&gt;        holds NDIVS/NIN^2, and Z( 2*N+5 ) holds the percentage of
!&gt;        shifts that failed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;        = 0: successful exit
!&gt;        &lt; 0: if the i-th argument is a scalar and had an illegal
!&gt;             value, then INFO = -i, if the i-th argument is an
!&gt;             array and the j-entry had an illegal value, then
!&gt;             INFO = -(i*100+j)
!&gt;        &gt; 0: the algorithm failed
!&gt;              = 1, a split was marked by a positive value in E
!&gt;              = 2, current block of Z not diagonalized after 100*N
!&gt;                   iterations (in inner while loop).  On exit Z holds
!&gt;                   a qd array with the same eigenvalues as the given Z.
!&gt;              = 3, termination criterion of outer while loop not met
!&gt;                   (program created more than N unreduced blocks)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Local Variables: I0:N0 defines a current unreduced segment of Z.
!&gt;  The shifts are accumulated in SIGMA. Iteration count is in ITER.
!&gt;  Ping-pong is controlled by PP (alternates between 0 and 1).
!&gt; </pre> <h3>subroutine slasq2 (integer n, real, dimension( * ) z, integer info)</h3>
<p><b>SLASQ2</b> computes all the eigenvalues of the symmetric positive definite tridiagonal matrix associated with the qd Array Z to high relative accuracy. Used by sbdsqr and sstegr.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASQ2 computes all the eigenvalues of the symmetric positive
!&gt; definite tridiagonal matrix associated with the qd array Z to high
!&gt; relative accuracy are computed to high relative accuracy, in the
!&gt; absence of denormalization, underflow and overflow.
!&gt;
!&gt; To see the relation of Z to the tridiagonal matrix, let L be a
!&gt; unit lower bidiagonal matrix with subdiagonals Z(2,4,6,,..) and
!&gt; let U be an upper bidiagonal matrix with 1's above and diagonal
!&gt; Z(1,3,5,,..). The tridiagonal is L*U or, if you prefer, the
!&gt; symmetric tridiagonal to which it is similar.
!&gt;
!&gt; Note : SLASQ2 defines a logical variable, IEEE, which is true
!&gt; on machines which follow ieee-754 floating-point standard in their
!&gt; handling of infinities and NaNs, and false otherwise. This variable
!&gt; is passed to SLASQ3.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;        The number of rows and columns in the matrix. N &gt;= 0.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension ( 4*N )
!&gt;        On entry Z holds the qd array. On exit, entries 1 to N hold
!&gt;        the eigenvalues in decreasing order, Z( 2*N+1 ) holds the
!&gt;        trace, and Z( 2*N+2 ) holds the sum of the eigenvalues. If
!&gt;        N &gt; 2, then Z( 2*N+3 ) holds the iteration count, Z( 2*N+4 )
!&gt;        holds NDIVS/NIN^2, and Z( 2*N+5 ) holds the percentage of
!&gt;        shifts that failed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;        = 0: successful exit
!&gt;        &lt; 0: if the i-th argument is a scalar and had an illegal
!&gt;             value, then INFO = -i, if the i-th argument is an
!&gt;             array and the j-entry had an illegal value, then
!&gt;             INFO = -(i*100+j)
!&gt;        &gt; 0: the algorithm failed
!&gt;              = 1, a split was marked by a positive value in E
!&gt;              = 2, current block of Z not diagonalized after 100*N
!&gt;                   iterations (in inner while loop).  On exit Z holds
!&gt;                   a qd array with the same eigenvalues as the given Z.
!&gt;              = 3, termination criterion of outer while loop not met
!&gt;                   (program created more than N unreduced blocks)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Local Variables: I0:N0 defines a current unreduced segment of Z.
!&gt;  The shifts are accumulated in SIGMA. Iteration count is in ITER.
!&gt;  Ping-pong is controlled by PP (alternates between 0 and 1).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
