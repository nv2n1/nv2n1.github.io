---
title: "laqps(3)"
name: "laqps"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqps/"
description: "laqps – laqps: step of geqp3"
---

<p>laqps – laqps: step of geqp3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqps (m, n, offset, nb, kb, a, lda, jpvt, tau, vn1, vn2, auxv, f, ldf) CLAQPS computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3. subroutine dlaqps (m, n, offset, nb, kb, a, lda, jpvt, tau, vn1, vn2, auxv, f, ldf) DLAQPS computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3. subroutine slaqps (m, n, offset, nb, kb, a, lda, jpvt, tau, vn1, vn2, auxv, f, ldf) SLAQPS computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3. subroutine zlaqps (m, n, offset, nb, kb, a, lda, jpvt, tau, vn1, vn2, auxv, f, ldf) ZLAQPS computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3.</p> <h2>Function Documentation</h2> <h3>subroutine claqps (integer m, integer n, integer offset, integer nb, integer kb, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, complex, dimension( * ) tau, real, dimension( * ) vn1, real, dimension( * ) vn2, complex, dimension( * ) auxv, complex, dimension( ldf, * ) f, integer ldf)</h3>
<p><b>CLAQPS</b> computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQPS computes a step of QR factorization with column pivoting
!&gt; of a complex M-by-N matrix A by using Blas-3.  It tries to factorize
!&gt; NB columns from A starting from the row OFFSET+1, and updates all
!&gt; of the matrix with Blas-3 xGEMM.
!&gt;
!&gt; In some cases, due to catastrophic cancellations, it cannot
!&gt; factorize NB columns.  Hence, the actual number of factorized
!&gt; columns is returned in KB.
!&gt;
!&gt; Block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of A that have been factorized in
!&gt;          previous steps.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to factorize.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns actually factorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, block A(OFFSET+1:M,1:KB) is the triangular
!&gt;          factor obtained and block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt;          The rest of the matrix, block A(OFFSET+1:M,KB+1:N) has
!&gt;          been updated.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          JPVT(I) = K &lt;==&gt; Column K of the full matrix A has been
!&gt;          permuted into position I in AP.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (KB)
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
<p><i>AUXV</i></p>

<pre>!&gt;          AUXV is COMPLEX array, dimension (NB)
!&gt;          Auxiliary vector.
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is COMPLEX array, dimension (LDF,NB)
!&gt;          Matrix  F**H = L * Y**H * A.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA</p>
<p> <br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h3>subroutine dlaqps (integer m, integer n, integer offset, integer nb, integer kb, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, double precision, dimension( * ) tau, double precision, dimension( * ) vn1, double precision, dimension( * ) vn2, double precision, dimension( * ) auxv, double precision, dimension( ldf, * ) f, integer ldf)</h3>
<p><b>DLAQPS</b> computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQPS computes a step of QR factorization with column pivoting
!&gt; of a real M-by-N matrix A by using Blas-3.  It tries to factorize
!&gt; NB columns from A starting from the row OFFSET+1, and updates all
!&gt; of the matrix with Blas-3 xGEMM.
!&gt;
!&gt; In some cases, due to catastrophic cancellations, it cannot
!&gt; factorize NB columns.  Hence, the actual number of factorized
!&gt; columns is returned in KB.
!&gt;
!&gt; Block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of A that have been factorized in
!&gt;          previous steps.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to factorize.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns actually factorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, block A(OFFSET+1:M,1:KB) is the triangular
!&gt;          factor obtained and block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt;          The rest of the matrix, block A(OFFSET+1:M,KB+1:N) has
!&gt;          been updated.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          JPVT(I) = K &lt;==&gt; Column K of the full matrix A has been
!&gt;          permuted into position I in AP.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (KB)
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
<p><i>AUXV</i></p>

<pre>!&gt;          AUXV is DOUBLE PRECISION array, dimension (NB)
!&gt;          Auxiliary vector.
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is DOUBLE PRECISION array, dimension (LDF,NB)
!&gt;          Matrix F**T = L*Y**T*A.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA
<br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h3>subroutine slaqps (integer m, integer n, integer offset, integer nb, integer kb, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, real, dimension( * ) tau, real, dimension( * ) vn1, real, dimension( * ) vn2, real, dimension( * ) auxv, real, dimension( ldf, * ) f, integer ldf)</h3>
<p><b>SLAQPS</b> computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQPS computes a step of QR factorization with column pivoting
!&gt; of a real M-by-N matrix A by using Blas-3.  It tries to factorize
!&gt; NB columns from A starting from the row OFFSET+1, and updates all
!&gt; of the matrix with Blas-3 xGEMM.
!&gt;
!&gt; In some cases, due to catastrophic cancellations, it cannot
!&gt; factorize NB columns.  Hence, the actual number of factorized
!&gt; columns is returned in KB.
!&gt;
!&gt; Block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of A that have been factorized in
!&gt;          previous steps.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to factorize.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns actually factorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, block A(OFFSET+1:M,1:KB) is the triangular
!&gt;          factor obtained and block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt;          The rest of the matrix, block A(OFFSET+1:M,KB+1:N) has
!&gt;          been updated.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          JPVT(I) = K &lt;==&gt; Column K of the full matrix A has been
!&gt;          permuted into position I in AP.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (KB)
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
<p><i>AUXV</i></p>

<pre>!&gt;          AUXV is REAL array, dimension (NB)
!&gt;          Auxiliary vector.
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is REAL array, dimension (LDF,NB)
!&gt;          Matrix F**T = L*Y**T*A.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>G. Quintana-Orti, Depto. de Informatica, Universidad Jaime I, Spain X. Sun, Computer Science Dept., Duke University, USA</p>
<p> <br/> Partial column norm updating strategy modified on April 2011 Z. Drmac and Z. Bujanovic, Dept. of Mathematics, University of Zagreb, Croatia.</p>
<p><b>References:</b></p>
<p>LAPACK Working Note 176</p> <h3>subroutine zlaqps (integer m, integer n, integer offset, integer nb, integer kb, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) jpvt, complex*16, dimension( * ) tau, double precision, dimension( * ) vn1, double precision, dimension( * ) vn2, complex*16, dimension( * ) auxv, complex*16, dimension( ldf, * ) f, integer ldf)</h3>
<p><b>ZLAQPS</b> computes a step of QR factorization with column pivoting of a real m-by-n matrix A by using BLAS level 3.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQPS computes a step of QR factorization with column pivoting
!&gt; of a complex M-by-N matrix A by using Blas-3.  It tries to factorize
!&gt; NB columns from A starting from the row OFFSET+1, and updates all
!&gt; of the matrix with Blas-3 xGEMM.
!&gt;
!&gt; In some cases, due to catastrophic cancellations, it cannot
!&gt; factorize NB columns.  Hence, the actual number of factorized
!&gt; columns is returned in KB.
!&gt;
!&gt; Block A(1:OFFSET,1:N) is accordingly pivoted, but not factorized.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0
!&gt; </pre>
<p><i>OFFSET</i></p>

<pre>!&gt;          OFFSET is INTEGER
!&gt;          The number of rows of A that have been factorized in
!&gt;          previous steps.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to factorize.
!&gt; </pre>
<p><i>KB</i></p>

<pre>!&gt;          KB is INTEGER
!&gt;          The number of columns actually factorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, block A(OFFSET+1:M,1:KB) is the triangular
!&gt;          factor obtained and block A(1:OFFSET,1:N) has been
!&gt;          accordingly pivoted, but no factorized.
!&gt;          The rest of the matrix, block A(OFFSET+1:M,KB+1:N) has
!&gt;          been updated.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>JPVT</i></p>

<pre>!&gt;          JPVT is INTEGER array, dimension (N)
!&gt;          JPVT(I) = K &lt;==&gt; Column K of the full matrix A has been
!&gt;          permuted into position I in AP.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (KB)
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
<p><i>AUXV</i></p>

<pre>!&gt;          AUXV is COMPLEX*16 array, dimension (NB)
!&gt;          Auxiliary vector.
!&gt; </pre>
<p><i>F</i></p>

<pre>!&gt;          F is COMPLEX*16 array, dimension (LDF,NB)
!&gt;          Matrix F**H = L * Y**H * A.
!&gt; </pre>
<p><i>LDF</i></p>

<pre>!&gt;          LDF is INTEGER
!&gt;          The leading dimension of the array F. LDF &gt;= max(1,N).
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
