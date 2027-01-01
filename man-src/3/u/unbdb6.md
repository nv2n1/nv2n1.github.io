---
title: "unbdb6(3)"
name: "unbdb6"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unbdb6/"
description: "unbdb6 – {un,or}bdb6: step in uncsd2by1"
---

<p>unbdb6 – {un,or}bdb6: step in uncsd2by1</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunbdb6 (m1, m2, n, x1, incx1, x2, incx2, q1, ldq1, q2, ldq2, work, lwork, info) CUNBDB6 subroutine dorbdb6 (m1, m2, n, x1, incx1, x2, incx2, q1, ldq1, q2, ldq2, work, lwork, info) DORBDB6 subroutine sorbdb6 (m1, m2, n, x1, incx1, x2, incx2, q1, ldq1, q2, ldq2, work, lwork, info) SORBDB6 subroutine zunbdb6 (m1, m2, n, x1, incx1, x2, incx2, q1, ldq1, q2, ldq2, work, lwork, info) ZUNBDB6</p> <h2>Function Documentation</h2> <h3>subroutine cunbdb6 (integer m1, integer m2, integer n, complex, dimension(*) x1, integer incx1, complex, dimension(*) x2, integer incx2, complex, dimension(ldq1,*) q1, integer ldq1, complex, dimension(ldq2,*) q2, integer ldq2, complex, dimension(*) work, integer lwork, integer info)</h3>
<p><b>CUNBDB6</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNBDB6 orthogonalizes the column vector
!&gt;      X = [ X1 ]
!&gt;          [ X2 ]
!&gt; with respect to the columns of
!&gt;      Q = [ Q1 ] .
!&gt;          [ Q2 ]
!&gt; The columns of Q must be orthonormal. The orthogonalized vector will
!&gt; be zero if and only if it lies entirely in the range of Q.
!&gt;
!&gt; The projection is computed with at most two iterations of the
!&gt; classical Gram-Schmidt algorithm, see
!&gt; * L. Giraud, J. Langou, M. Rozložník. 
!&gt;   2002. CERFACS Technical Report No. TR/PA/02/33. URL:
!&gt;   https://www.cerfacs.fr/algor/reports/2002/TR_PA_02_33.pdf
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M1</i></p>
<pre>!&gt;          M1 is INTEGER
!&gt;           The dimension of X1 and the number of rows in Q1. 0 &lt;= M1.
!&gt; </pre>
<p><i>M2</i></p>

<pre>!&gt;          M2 is INTEGER
!&gt;           The dimension of X2 and the number of rows in Q2. 0 &lt;= M2.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The number of columns in Q1 and Q2. 0 &lt;= N.
!&gt; </pre>
<p><i>X1</i></p>

<pre>!&gt;          X1 is COMPLEX array, dimension (M1)
!&gt;           On entry, the top part of the vector to be orthogonalized.
!&gt;           On exit, the top part of the projected vector.
!&gt; </pre>
<p><i>INCX1</i></p>

<pre>!&gt;          INCX1 is INTEGER
!&gt;           Increment for entries of X1.
!&gt; </pre>
<p><i>X2</i></p>

<pre>!&gt;          X2 is COMPLEX array, dimension (M2)
!&gt;           On entry, the bottom part of the vector to be
!&gt;           orthogonalized. On exit, the bottom part of the projected
!&gt;           vector.
!&gt; </pre>
<p><i>INCX2</i></p>

<pre>!&gt;          INCX2 is INTEGER
!&gt;           Increment for entries of X2.
!&gt; </pre>
<p><i>Q1</i></p>

<pre>!&gt;          Q1 is COMPLEX array, dimension (LDQ1, N)
!&gt;           The top part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ1</i></p>

<pre>!&gt;          LDQ1 is INTEGER
!&gt;           The leading dimension of Q1. LDQ1 &gt;= M1.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is COMPLEX array, dimension (LDQ2, N)
!&gt;           The bottom part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;           The leading dimension of Q2. LDQ2 &gt;= M2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dorbdb6 (integer m1, integer m2, integer n, double precision, dimension(*) x1, integer incx1, double precision, dimension(*) x2, integer incx2, double precision, dimension(ldq1,*) q1, integer ldq1, double precision, dimension(ldq2,*) q2, integer ldq2, double precision, dimension(*) work, integer lwork, integer info)</h3>
<p><b>DORBDB6</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORBDB6 orthogonalizes the column vector
!&gt;      X = [ X1 ]
!&gt;          [ X2 ]
!&gt; with respect to the columns of
!&gt;      Q = [ Q1 ] .
!&gt;          [ Q2 ]
!&gt; The columns of Q must be orthonormal. The orthogonalized vector will
!&gt; be zero if and only if it lies entirely in the range of Q.
!&gt;
!&gt; The projection is computed with at most two iterations of the
!&gt; classical Gram-Schmidt algorithm, see
!&gt; * L. Giraud, J. Langou, M. Rozložník. 
!&gt;   2002. CERFACS Technical Report No. TR/PA/02/33. URL:
!&gt;   https://www.cerfacs.fr/algor/reports/2002/TR_PA_02_33.pdf
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M1</i></p>
<pre>!&gt;          M1 is INTEGER
!&gt;           The dimension of X1 and the number of rows in Q1. 0 &lt;= M1.
!&gt; </pre>
<p><i>M2</i></p>

<pre>!&gt;          M2 is INTEGER
!&gt;           The dimension of X2 and the number of rows in Q2. 0 &lt;= M2.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The number of columns in Q1 and Q2. 0 &lt;= N.
!&gt; </pre>
<p><i>X1</i></p>

<pre>!&gt;          X1 is DOUBLE PRECISION array, dimension (M1)
!&gt;           On entry, the top part of the vector to be orthogonalized.
!&gt;           On exit, the top part of the projected vector.
!&gt; </pre>
<p><i>INCX1</i></p>

<pre>!&gt;          INCX1 is INTEGER
!&gt;           Increment for entries of X1.
!&gt; </pre>
<p><i>X2</i></p>

<pre>!&gt;          X2 is DOUBLE PRECISION array, dimension (M2)
!&gt;           On entry, the bottom part of the vector to be
!&gt;           orthogonalized. On exit, the bottom part of the projected
!&gt;           vector.
!&gt; </pre>
<p><i>INCX2</i></p>

<pre>!&gt;          INCX2 is INTEGER
!&gt;           Increment for entries of X2.
!&gt; </pre>
<p><i>Q1</i></p>

<pre>!&gt;          Q1 is DOUBLE PRECISION array, dimension (LDQ1, N)
!&gt;           The top part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ1</i></p>

<pre>!&gt;          LDQ1 is INTEGER
!&gt;           The leading dimension of Q1. LDQ1 &gt;= M1.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is DOUBLE PRECISION array, dimension (LDQ2, N)
!&gt;           The bottom part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;           The leading dimension of Q2. LDQ2 &gt;= M2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sorbdb6 (integer m1, integer m2, integer n, real, dimension(*) x1, integer incx1, real, dimension(*) x2, integer incx2, real, dimension(ldq1,*) q1, integer ldq1, real, dimension(ldq2,*) q2, integer ldq2, real, dimension(*) work, integer lwork, integer info)</h3>
<p><b>SORBDB6</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORBDB6 orthogonalizes the column vector
!&gt;      X = [ X1 ]
!&gt;          [ X2 ]
!&gt; with respect to the columns of
!&gt;      Q = [ Q1 ] .
!&gt;          [ Q2 ]
!&gt; The columns of Q must be orthonormal. The orthogonalized vector will
!&gt; be zero if and only if it lies entirely in the range of Q.
!&gt;
!&gt; The projection is computed with at most two iterations of the
!&gt; classical Gram-Schmidt algorithm, see
!&gt; * L. Giraud, J. Langou, M. Rozložník. 
!&gt;   2002. CERFACS Technical Report No. TR/PA/02/33. URL:
!&gt;   https://www.cerfacs.fr/algor/reports/2002/TR_PA_02_33.pdf
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M1</i></p>
<pre>!&gt;          M1 is INTEGER
!&gt;           The dimension of X1 and the number of rows in Q1. 0 &lt;= M1.
!&gt; </pre>
<p><i>M2</i></p>

<pre>!&gt;          M2 is INTEGER
!&gt;           The dimension of X2 and the number of rows in Q2. 0 &lt;= M2.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The number of columns in Q1 and Q2. 0 &lt;= N.
!&gt; </pre>
<p><i>X1</i></p>

<pre>!&gt;          X1 is REAL array, dimension (M1)
!&gt;           On entry, the top part of the vector to be orthogonalized.
!&gt;           On exit, the top part of the projected vector.
!&gt; </pre>
<p><i>INCX1</i></p>

<pre>!&gt;          INCX1 is INTEGER
!&gt;           Increment for entries of X1.
!&gt; </pre>
<p><i>X2</i></p>

<pre>!&gt;          X2 is REAL array, dimension (M2)
!&gt;           On entry, the bottom part of the vector to be
!&gt;           orthogonalized. On exit, the bottom part of the projected
!&gt;           vector.
!&gt; </pre>
<p><i>INCX2</i></p>

<pre>!&gt;          INCX2 is INTEGER
!&gt;           Increment for entries of X2.
!&gt; </pre>
<p><i>Q1</i></p>

<pre>!&gt;          Q1 is REAL array, dimension (LDQ1, N)
!&gt;           The top part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ1</i></p>

<pre>!&gt;          LDQ1 is INTEGER
!&gt;           The leading dimension of Q1. LDQ1 &gt;= M1.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is REAL array, dimension (LDQ2, N)
!&gt;           The bottom part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;           The leading dimension of Q2. LDQ2 &gt;= M2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zunbdb6 (integer m1, integer m2, integer n, complex*16, dimension(*) x1, integer incx1, complex*16, dimension(*) x2, integer incx2, complex*16, dimension(ldq1,*) q1, integer ldq1, complex*16, dimension(ldq2,*) q2, integer ldq2, complex*16, dimension(*) work, integer lwork, integer info)</h3>
<p><b>ZUNBDB6</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNBDB6 orthogonalizes the column vector
!&gt;      X = [ X1 ]
!&gt;          [ X2 ]
!&gt; with respect to the columns of
!&gt;      Q = [ Q1 ] .
!&gt;          [ Q2 ]
!&gt; The columns of Q must be orthonormal. The orthogonalized vector will
!&gt; be zero if and only if it lies entirely in the range of Q.
!&gt;
!&gt; The projection is computed with at most two iterations of the
!&gt; classical Gram-Schmidt algorithm, see
!&gt; * L. Giraud, J. Langou, M. Rozložník. 
!&gt;   2002. CERFACS Technical Report No. TR/PA/02/33. URL:
!&gt;   https://www.cerfacs.fr/algor/reports/2002/TR_PA_02_33.pdf
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M1</i></p>
<pre>!&gt;          M1 is INTEGER
!&gt;           The dimension of X1 and the number of rows in Q1. 0 &lt;= M1.
!&gt; </pre>
<p><i>M2</i></p>

<pre>!&gt;          M2 is INTEGER
!&gt;           The dimension of X2 and the number of rows in Q2. 0 &lt;= M2.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The number of columns in Q1 and Q2. 0 &lt;= N.
!&gt; </pre>
<p><i>X1</i></p>

<pre>!&gt;          X1 is COMPLEX*16 array, dimension (M1)
!&gt;           On entry, the top part of the vector to be orthogonalized.
!&gt;           On exit, the top part of the projected vector.
!&gt; </pre>
<p><i>INCX1</i></p>

<pre>!&gt;          INCX1 is INTEGER
!&gt;           Increment for entries of X1.
!&gt; </pre>
<p><i>X2</i></p>

<pre>!&gt;          X2 is COMPLEX*16 array, dimension (M2)
!&gt;           On entry, the bottom part of the vector to be
!&gt;           orthogonalized. On exit, the bottom part of the projected
!&gt;           vector.
!&gt; </pre>
<p><i>INCX2</i></p>

<pre>!&gt;          INCX2 is INTEGER
!&gt;           Increment for entries of X2.
!&gt; </pre>
<p><i>Q1</i></p>

<pre>!&gt;          Q1 is COMPLEX*16 array, dimension (LDQ1, N)
!&gt;           The top part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ1</i></p>

<pre>!&gt;          LDQ1 is INTEGER
!&gt;           The leading dimension of Q1. LDQ1 &gt;= M1.
!&gt; </pre>
<p><i>Q2</i></p>

<pre>!&gt;          Q2 is COMPLEX*16 array, dimension (LDQ2, N)
!&gt;           The bottom part of the orthonormal basis matrix.
!&gt; </pre>
<p><i>LDQ2</i></p>

<pre>!&gt;          LDQ2 is INTEGER
!&gt;           The leading dimension of Q2. LDQ2 &gt;= M2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
