---
title: "lascl2(3)"
name: "lascl2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lascl2/"
description: "lascl2 – lascl2: diagonal scale matrix, A = D A"
---

<p>lascl2 – lascl2: diagonal scale matrix, A = D A</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clascl2 (m, n, d, x, ldx) CLASCL2 performs diagonal scaling on a matrix. subroutine dlascl2 (m, n, d, x, ldx) DLASCL2 performs diagonal scaling on a matrix. subroutine slascl2 (m, n, d, x, ldx) SLASCL2 performs diagonal scaling on a matrix. subroutine zlascl2 (m, n, d, x, ldx) ZLASCL2 performs diagonal scaling on a matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clascl2 (integer m, integer n, real, dimension( * ) d, complex, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>CLASCL2</b> performs diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASCL2 performs a diagonal scaling on a matrix:
!&gt;   x &lt;-- D * x
!&gt; where the diagonal REAL matrix D is stored as a matrix.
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

<p>NAG Ltd.</p> <h3>subroutine dlascl2 (integer m, integer n, double precision, dimension( * ) d, double precision, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>DLASCL2</b> performs diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASCL2 performs a diagonal scaling on a matrix:
!&gt;   x &lt;-- D * x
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

<pre>!&gt;          D is DOUBLE PRECISION array, length M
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

<p>NAG Ltd.</p> <h3>subroutine slascl2 (integer m, integer n, real, dimension( * ) d, real, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>SLASCL2</b> performs diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASCL2 performs a diagonal scaling on a matrix:
!&gt;   x &lt;-- D * x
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

<p>NAG Ltd.</p> <h3>subroutine zlascl2 (integer m, integer n, double precision, dimension( * ) d, complex*16, dimension( ldx, * ) x, integer ldx)</h3>
<p><b>ZLASCL2</b> performs diagonal scaling on a matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASCL2 performs a diagonal scaling on a matrix:
!&gt;   x &lt;-- D * x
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
