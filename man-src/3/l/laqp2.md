---
title: "laqp2(3)"
name: "laqp2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqp2/"
description: "laqp2 – laqp2: step of geqp3"
---

<p>laqp2 – laqp2: step of geqp3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqp2 (m, n, offset, a, lda, jpvt, tau, vn1, vn2, work) CLAQP2 computes a QR factorization with column pivoting of the matrix block. subroutine dlaqp2 (m, n, offset, a, lda, jpvt, tau, vn1, vn2, work) DLAQP2 computes a QR factorization with column pivoting of the matrix block. subroutine slaqp2 (m, n, offset, a, lda, jpvt, tau, vn1, vn2, work) SLAQP2 computes a QR factorization with column pivoting of the matrix block. subroutine zlaqp2 (m, n, offset, a, lda, jpvt, tau, vn1, vn2, work) ZLAQP2 computes a QR factorization with column pivoting of the matrix block.</p> <h2>Function Documentation</h2> <h3>subroutine claqp2 (integer m, integer n, integer offset, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, complex, dimension( * ) tau, real, dimension( * ) vn1, real, dimension( * ) vn2, complex, dimension( * ) work)</h3>
<p><b>CLAQP2</b> computes a QR factorization with column pivoting of the matrix block.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQP2 computes a QR factorization with column pivoting of
!&gt; the block A(OFFSET+1:M,1:N).
!&gt; The block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of the matrix A that must be pivoted
!&gt;          but no factorized. OFFSET &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of block A(OFFSET+1:M,1:N) is
!&gt;          the triangular factor obtained; the elements in block
!&gt;          A(OFFSET+1:M,1:N) below the diagonal, together with the
!&gt;          array TAU, represent the orthogonal matrix Q as a product of
!&gt;          elementary reflectors. Block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(i) = 0,
!&gt;          the i-th column of A is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of A*P
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>VN1</i></p>

<pre>!&gt;          VN1 is REAL array, dimension (N)
!&gt;          The vector with the partial column norms.
!&gt; </pre>
<p><i>VN2</i></p>

<pre>!&gt;          VN2 is REAL array, dimension (N)
!&gt;          The vector with the exact column norms.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA
<br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h3>subroutine dlaqp2 (integer m, integer n, integer offset, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, double precision, dimension( * ) tau, double precision, dimension( * ) vn1, double precision, dimension( * ) vn2, double precision, dimension( * ) work)</h3>
<p><b>DLAQP2</b> computes a QR factorization with column pivoting of the matrix block.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQP2 computes a QR factorization with column pivoting of
!&gt; the block A(OFFSET+1:M,1:N).
!&gt; The block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of the matrix A that must be pivoted
!&gt;          but no factorized. OFFSET &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of block A(OFFSET+1:M,1:N) is
!&gt;          the triangular factor obtained; the elements in block
!&gt;          A(OFFSET+1:M,1:N) below the diagonal, together with the
!&gt;          array TAU, represent the orthogonal matrix Q as a product of
!&gt;          elementary reflectors. Block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(i) = 0,
!&gt;          the i-th column of A is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of A*P
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>VN1</i></p>

<pre>!&gt;          VN1 is DOUBLE PRECISION array, dimension (N)
!&gt;          The vector with the partial column norms.
!&gt; </pre>
<p><i>VN2</i></p>

<pre>!&gt;          VN2 is DOUBLE PRECISION array, dimension (N)
!&gt;          The vector with the exact column norms.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA
<br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h3>subroutine slaqp2 (integer m, integer n, integer offset, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, real, dimension( * ) tau, real, dimension( * ) vn1, real, dimension( * ) vn2, real, dimension( * ) work)</h3>
<p><b>SLAQP2</b> computes a QR factorization with column pivoting of the matrix block.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQP2 computes a QR factorization with column pivoting of
!&gt; the block A(OFFSET+1:M,1:N).
!&gt; The block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of the matrix A that must be pivoted
!&gt;          but no factorized. OFFSET &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of block A(OFFSET+1:M,1:N) is
!&gt;          the triangular factor obtained; the elements in block
!&gt;          A(OFFSET+1:M,1:N) below the diagonal, together with the
!&gt;          array TAU, represent the orthogonal matrix Q as a product of
!&gt;          elementary reflectors. Block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(i) = 0,
!&gt;          the i-th column of A is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of A*P
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>VN1</i></p>

<pre>!&gt;          VN1 is REAL array, dimension (N)
!&gt;          The vector with the partial column norms.
!&gt; </pre>
<p><i>VN2</i></p>

<pre>!&gt;          VN2 is REAL array, dimension (N)
!&gt;          The vector with the exact column norms.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA
<br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h3>subroutine zlaqp2 (integer m, integer n, integer offset, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, complex*16, dimension( * ) tau, double precision, dimension( * ) vn1, double precision, dimension( * ) vn2, complex*16, dimension( * ) work)</h3>
<p><b>ZLAQP2</b> computes a QR factorization with column pivoting of the matrix block.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQP2 computes a QR factorization with column pivoting of
!&gt; the block A(OFFSET+1:M,1:N).
!&gt; The block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of the matrix A that must be pivoted
!&gt;          but no factorized. OFFSET &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the upper triangle of block A(OFFSET+1:M,1:N) is
!&gt;          the triangular factor obtained; the elements in block
!&gt;          A(OFFSET+1:M,1:N) below the diagonal, together with the
!&gt;          array TAU, represent the orthogonal matrix Q as a product of
!&gt;          elementary reflectors. Block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          On entry, if JPVT(i) .ne. 0, the i-th column of A is permuted
!&gt;          to the front of A*P (a leading column); if JPVT(i) = 0,
!&gt;          the i-th column of A is a free column.
!&gt;          On exit, if JPVT(i) = k, then the i-th column of A*P
!&gt;          was the k-th column of A.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (min(M,N))
!&gt;          The scalar factors of the elementary reflectors.
!&gt; </pre>
<p><i>VN1</i></p>

<pre>!&gt;          VN1 is DOUBLE PRECISION array, dimension (N)
!&gt;          The vector with the partial column norms.
!&gt; </pre>
<p><i>VN2</i></p>

<pre>!&gt;          VN2 is DOUBLE PRECISION array, dimension (N)
!&gt;          The vector with the exact column norms.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA
<br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
