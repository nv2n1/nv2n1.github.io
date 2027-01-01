---
title: "laqgb(3)"
name: "laqgb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqgb/"
description: "laqgb – laqgb: row/col scale matrix"
---

<p>laqgb – laqgb: row/col scale matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqgb (m, n, kl, ku, ab, ldab, r, c, rowcnd, colcnd, amax, equed) CLAQGB scales a general band matrix, using row and column scaling factors computed by sgbequ. subroutine dlaqgb (m, n, kl, ku, ab, ldab, r, c, rowcnd, colcnd, amax, equed) DLAQGB scales a general band matrix, using row and column scaling factors computed by sgbequ. subroutine slaqgb (m, n, kl, ku, ab, ldab, r, c, rowcnd, colcnd, amax, equed) SLAQGB scales a general band matrix, using row and column scaling factors computed by sgbequ. subroutine zlaqgb (m, n, kl, ku, ab, ldab, r, c, rowcnd, colcnd, amax, equed) ZLAQGB scales a general band matrix, using row and column scaling factors computed by sgbequ.</p> <h2>Function Documentation</h2> <h3>subroutine claqgb (integer m, integer n, integer kl, integer ku, complex, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) r, real, dimension( * ) c, real rowcnd, real colcnd, real amax, character equed)</h3>
<p><b>CLAQGB</b> scales a general band matrix, using row and column scaling factors computed by sgbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQGB equilibrates a general M by N band matrix A with KL
!&gt; subdiagonals and KU superdiagonals using the row and scaling factors
!&gt; in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, the equilibrated matrix, in the same storage format
!&gt;          as A.  See EQUED for the form of the equilibrated matrix.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDA &gt;= KL+KU+1.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (M)
!&gt;          The row scale factors for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;          The column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is REAL
!&gt;          Ratio of the smallest R(i) to the largest R(i).
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is REAL
!&gt;          Ratio of the smallest C(i) to the largest C(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if row or column scaling
!&gt;  should be done based on the ratio of the row or column scaling
!&gt;  factors.  If ROWCND &lt; THRESH, row scaling is done, and if
!&gt;  COLCND &lt; THRESH, column scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if row scaling
!&gt;  should be done based on the absolute size of the largest matrix
!&gt;  element.  If AMAX &gt; LARGE or AMAX &lt; SMALL, row scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaqgb (integer m, integer n, integer kl, integer ku, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision rowcnd, double precision colcnd, double precision amax, character equed)</h3>
<p><b>DLAQGB</b> scales a general band matrix, using row and column scaling factors computed by sgbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQGB equilibrates a general M by N band matrix A with KL
!&gt; subdiagonals and KU superdiagonals using the row and scaling factors
!&gt; in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, the equilibrated matrix, in the same storage format
!&gt;          as A.  See EQUED for the form of the equilibrated matrix.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDA &gt;= KL+KU+1.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (M)
!&gt;          The row scale factors for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;          The column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is DOUBLE PRECISION
!&gt;          Ratio of the smallest R(i) to the largest R(i).
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is DOUBLE PRECISION
!&gt;          Ratio of the smallest C(i) to the largest C(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if row or column scaling
!&gt;  should be done based on the ratio of the row or column scaling
!&gt;  factors.  If ROWCND &lt; THRESH, row scaling is done, and if
!&gt;  COLCND &lt; THRESH, column scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if row scaling
!&gt;  should be done based on the absolute size of the largest matrix
!&gt;  element.  If AMAX &gt; LARGE or AMAX &lt; SMALL, row scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaqgb (integer m, integer n, integer kl, integer ku, real, dimension( ldab, * ) ab, integer ldab, real, dimension( * ) r, real, dimension( * ) c, real rowcnd, real colcnd, real amax, character equed)</h3>
<p><b>SLAQGB</b> scales a general band matrix, using row and column scaling factors computed by sgbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQGB equilibrates a general M by N band matrix A with KL
!&gt; subdiagonals and KU superdiagonals using the row and scaling factors
!&gt; in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, the equilibrated matrix, in the same storage format
!&gt;          as A.  See EQUED for the form of the equilibrated matrix.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDA &gt;= KL+KU+1.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (M)
!&gt;          The row scale factors for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;          The column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is REAL
!&gt;          Ratio of the smallest R(i) to the largest R(i).
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is REAL
!&gt;          Ratio of the smallest C(i) to the largest C(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if row or column scaling
!&gt;  should be done based on the ratio of the row or column scaling
!&gt;  factors.  If ROWCND &lt; THRESH, row scaling is done, and if
!&gt;  COLCND &lt; THRESH, column scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if row scaling
!&gt;  should be done based on the absolute size of the largest matrix
!&gt;  element.  If AMAX &gt; LARGE or AMAX &lt; SMALL, row scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaqgb (integer m, integer n, integer kl, integer ku, complex*16, dimension( ldab, * ) ab, integer ldab, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision rowcnd, double precision colcnd, double precision amax, character equed)</h3>
<p><b>ZLAQGB</b> scales a general band matrix, using row and column scaling factors computed by sgbequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQGB equilibrates a general M by N band matrix A with KL
!&gt; subdiagonals and KU superdiagonals using the row and scaling factors
!&gt; in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, the equilibrated matrix, in the same storage format
!&gt;          as A.  See EQUED for the form of the equilibrated matrix.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDA &gt;= KL+KU+1.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (M)
!&gt;          The row scale factors for A.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;          The column scale factors for A.
!&gt; </pre>
<p><i>ROWCND</i></p>

<pre>!&gt;          ROWCND is DOUBLE PRECISION
!&gt;          Ratio of the smallest R(i) to the largest R(i).
!&gt; </pre>
<p><i>COLCND</i></p>

<pre>!&gt;          COLCND is DOUBLE PRECISION
!&gt;          Ratio of the smallest C(i) to the largest C(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if row or column scaling
!&gt;  should be done based on the ratio of the row or column scaling
!&gt;  factors.  If ROWCND &lt; THRESH, row scaling is done, and if
!&gt;  COLCND &lt; THRESH, column scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if row scaling
!&gt;  should be done based on the absolute size of the largest matrix
!&gt;  element.  If AMAX &gt; LARGE or AMAX &lt; SMALL, row scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
