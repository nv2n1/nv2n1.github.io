---
title: "laqge(3)"
name: "laqge"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqge/"
description: "laqge – laqge: row/col scale matrix"
---

<p>laqge – laqge: row/col scale matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqge (m, n, a, lda, r, c, rowcnd, colcnd, amax, equed) CLAQGE scales a general rectangular matrix, using row and column scaling factors computed by sgeequ. subroutine dlaqge (m, n, a, lda, r, c, rowcnd, colcnd, amax, equed) DLAQGE scales a general rectangular matrix, using row and column scaling factors computed by sgeequ. subroutine slaqge (m, n, a, lda, r, c, rowcnd, colcnd, amax, equed) SLAQGE scales a general rectangular matrix, using row and column scaling factors computed by sgeequ. subroutine zlaqge (m, n, a, lda, r, c, rowcnd, colcnd, amax, equed) ZLAQGE scales a general rectangular matrix, using row and column scaling factors computed by sgeequ.</p> <h2>Function Documentation</h2> <h3>subroutine claqge (integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) r, real, dimension( * ) c, real rowcnd, real colcnd, real amax, character equed)</h3>
<p><b>CLAQGE</b> scales a general rectangular matrix, using row and column scaling factors computed by sgeequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQGE equilibrates a general M by N matrix A using the row and
!&gt; column scaling factors in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M by N matrix A.
!&gt;          On exit, the equilibrated matrix.  See EQUED for the form of
!&gt;          the equilibrated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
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

<p>NAG Ltd.</p> <h3>subroutine dlaqge (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision rowcnd, double precision colcnd, double precision amax, character equed)</h3>
<p><b>DLAQGE</b> scales a general rectangular matrix, using row and column scaling factors computed by sgeequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQGE equilibrates a general M by N matrix A using the row and
!&gt; column scaling factors in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M by N matrix A.
!&gt;          On exit, the equilibrated matrix.  See EQUED for the form of
!&gt;          the equilibrated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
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

<p>NAG Ltd.</p> <h3>subroutine slaqge (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) r, real, dimension( * ) c, real rowcnd, real colcnd, real amax, character equed)</h3>
<p><b>SLAQGE</b> scales a general rectangular matrix, using row and column scaling factors computed by sgeequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQGE equilibrates a general M by N matrix A using the row and
!&gt; column scaling factors in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M by N matrix A.
!&gt;          On exit, the equilibrated matrix.  See EQUED for the form of
!&gt;          the equilibrated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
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

<p>NAG Ltd.</p> <h3>subroutine zlaqge (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision rowcnd, double precision colcnd, double precision amax, character equed)</h3>
<p><b>ZLAQGE</b> scales a general rectangular matrix, using row and column scaling factors computed by sgeequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQGE equilibrates a general M by N matrix A using the row and
!&gt; column scaling factors in the vectors R and C.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M by N matrix A.
!&gt;          On exit, the equilibrated matrix.  See EQUED for the form of
!&gt;          the equilibrated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(M,1).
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
