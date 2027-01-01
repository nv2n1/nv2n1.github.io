---
title: "larscl2(3)"
name: "larscl2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larscl2/"
description: "larscl2 – larscl2: reciprocal diagonal scale matrix, A = D^{-1} A"
---

<p>larscl2 – larscl2: reciprocal diagonal scale matrix, A = D^{-1} A</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarscl2 (m, n, d, x, ldx) CLARSCL2 performs reciprocal diagonal scaling on a matrix. subroutine dlarscl2 (m, n, d, x, ldx) DLARSCL2 performs reciprocal diagonal scaling on a matrix. subroutine slarscl2 (m, n, d, x, ldx) SLARSCL2 performs reciprocal diagonal scaling on a matrix. subroutine zlarscl2 (m, n, d, x, ldx) ZLARSCL2 performs reciprocal diagonal scaling on a matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clarscl2 (integer m, integer n, real, dimension( * ) d, complex, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>CLARSCL2</b> performs reciprocal diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARSCL2 performs a reciprocal diagonal scaling on a matrix:
!&gt;   x &lt;-- inv(D) * x
!&gt; where the REAL diagonal matrix D is stored as a vector.
!&gt;
!&gt; Eventually to be replaced by BLAS_cge_diag_scale in the new BLAS
!&gt; standard.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;     The number of rows of D and X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of columns of X. N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, length M
!&gt;     Diagonal matrix D, stored as a vector of length M.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,N)
!&gt;     On entry, the matrix X to be scaled by D.
!&gt;     On exit, the scaled matrix.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the matrix X. LDX &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlarscl2 (integer m, integer n, double precision, dimension( * ) d, double precision, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>DLARSCL2</b> performs reciprocal diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARSCL2 performs a reciprocal diagonal scaling on a matrix:
!&gt;   x &lt;-- inv(D) * x
!&gt; where the diagonal matrix D is stored as a vector.
!&gt;
!&gt; Eventually to be replaced by BLAS_dge_diag_scale in the new BLAS
!&gt; standard.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;     The number of rows of D and X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of columns of X. N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (M)
!&gt;     Diagonal matrix D, stored as a vector of length M.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,N)
!&gt;     On entry, the matrix X to be scaled by D.
!&gt;     On exit, the scaled matrix.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the matrix X. LDX &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slarscl2 (integer m, integer n, real, dimension( * ) d, real, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>SLARSCL2</b> performs reciprocal diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARSCL2 performs a reciprocal diagonal scaling on a matrix:
!&gt;   x &lt;-- inv(D) * x
!&gt; where the diagonal matrix D is stored as a vector.
!&gt;
!&gt; Eventually to be replaced by BLAS_sge_diag_scale in the new BLAS
!&gt; standard.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;     The number of rows of D and X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of columns of X. N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, length M
!&gt;     Diagonal matrix D, stored as a vector of length M.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,N)
!&gt;     On entry, the matrix X to be scaled by D.
!&gt;     On exit, the scaled matrix.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the matrix X. LDX &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlarscl2 (integer m, integer n, double precision, dimension( * ) d, complex*16, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>ZLARSCL2</b> performs reciprocal diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARSCL2 performs a reciprocal diagonal scaling on a matrix:
!&gt;   x &lt;-- inv(D) * x
!&gt; where the DOUBLE PRECISION diagonal matrix D is stored as a vector.
!&gt;
!&gt; Eventually to be replaced by BLAS_zge_diag_scale in the new BLAS
!&gt; standard.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;     The number of rows of D and X. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of columns of X. N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, length M
!&gt;     Diagonal matrix D, stored as a vector of length M.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,N)
!&gt;     On entry, the matrix X to be scaled by D.
!&gt;     On exit, the scaled matrix.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the matrix X. LDX &gt;= M.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
