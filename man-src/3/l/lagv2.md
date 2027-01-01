---
title: "lagv2(3)"
name: "lagv2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lagv2/"
description: "lagv2 – lagv2: 2x2 generalized Schur factor"
---

<p>lagv2 – lagv2: 2x2 generalized Schur factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlagv2 (a, lda, b, ldb, alphar, alphai, beta, csl, snl, csr, snr) DLAGV2 computes the Generalized Schur factorization of a real 2-by-2 matrix pencil (A,B) where B is upper triangular. subroutine slagv2 (a, lda, b, ldb, alphar, alphai, beta, csl, snl, csr, snr) SLAGV2 computes the Generalized Schur factorization of a real 2-by-2 matrix pencil (A,B) where B is upper triangular.</p> <h2>Function Documentation</h2> <h3>subroutine dlagv2 (double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( 2 ) alphar, double precision, dimension( 2 ) alphai, double precision, dimension( 2 ) beta, double precision csl, double precision snl, double precision csr, double precision snr)</h3>
<p><b>DLAGV2</b> computes the Generalized Schur factorization of a real 2-by-2 matrix pencil (A,B) where B is upper triangular.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAGV2 computes the Generalized Schur factorization of a real 2-by-2
!&gt; matrix pencil (A,B) where B is upper triangular. This routine
!&gt; computes orthogonal (rotation) matrices given by CSL, SNL and CSR,
!&gt; SNR such that
!&gt;
!&gt; 1) if the pencil (A,B) has two real eigenvalues (include 0/0 or 1/0
!&gt;    types), then
!&gt;
!&gt;    [ a11 a12 ] := [  CSL  SNL ] [ a11 a12 ] [  CSR -SNR ]
!&gt;    [  0  a22 ]    [ -SNL  CSL ] [ a21 a22 ] [  SNR  CSR ]
!&gt;
!&gt;    [ b11 b12 ] := [  CSL  SNL ] [ b11 b12 ] [  CSR -SNR ]
!&gt;    [  0  b22 ]    [ -SNL  CSL ] [  0  b22 ] [  SNR  CSR ],
!&gt;
!&gt; 2) if the pencil (A,B) has a pair of complex conjugate eigenvalues,
!&gt;    then
!&gt;
!&gt;    [ a11 a12 ] := [  CSL  SNL ] [ a11 a12 ] [  CSR -SNR ]
!&gt;    [ a21 a22 ]    [ -SNL  CSL ] [ a21 a22 ] [  SNR  CSR ]
!&gt;
!&gt;    [ b11  0  ] := [  CSL  SNL ] [ b11 b12 ] [  CSR -SNR ]
!&gt;    [  0  b22 ]    [ -SNL  CSL ] [  0  b22 ] [  SNR  CSR ]
!&gt;
!&gt;    where b11 &gt;= b22 &gt; 0.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, 2)
!&gt;          On entry, the 2 x 2 matrix A.
!&gt;          On exit, A is overwritten by the ``A-part'' of the
!&gt;          generalized Schur form.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          THe leading dimension of the array A.  LDA &gt;= 2.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, 2)
!&gt;          On entry, the upper triangular 2 x 2 matrix B.
!&gt;          On exit, B is overwritten by the ``B-part'' of the
!&gt;          generalized Schur form.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          THe leading dimension of the array B.  LDB &gt;= 2.
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is DOUBLE PRECISION array, dimension (2)
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is DOUBLE PRECISION array, dimension (2)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (2)
!&gt;          (ALPHAR(k)+i*ALPHAI(k))/BETA(k) are the eigenvalues of the
!&gt;          pencil (A,B), k=1,2, i = sqrt(-1).  Note that BETA(k) may
!&gt;          be zero.
!&gt; </pre>
<p><i>CSL</i></p>

<pre>!&gt;          CSL is DOUBLE PRECISION
!&gt;          The cosine of the left rotation matrix.
!&gt; </pre>
<p><i>SNL</i></p>

<pre>!&gt;          SNL is DOUBLE PRECISION
!&gt;          The sine of the left rotation matrix.
!&gt; </pre>
<p><i>CSR</i></p>

<pre>!&gt;          CSR is DOUBLE PRECISION
!&gt;          The cosine of the right rotation matrix.
!&gt; </pre>
<p><i>SNR</i></p>

<pre>!&gt;          SNR is DOUBLE PRECISION
!&gt;          The sine of the right rotation matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h3>subroutine slagv2 (real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( 2 ) alphar, real, dimension( 2 ) alphai, real, dimension( 2 ) beta, real csl, real snl, real csr, real snr)</h3>
<p><b>SLAGV2</b> computes the Generalized Schur factorization of a real 2-by-2 matrix pencil (A,B) where B is upper triangular.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAGV2 computes the Generalized Schur factorization of a real 2-by-2
!&gt; matrix pencil (A,B) where B is upper triangular. This routine
!&gt; computes orthogonal (rotation) matrices given by CSL, SNL and CSR,
!&gt; SNR such that
!&gt;
!&gt; 1) if the pencil (A,B) has two real eigenvalues (include 0/0 or 1/0
!&gt;    types), then
!&gt;
!&gt;    [ a11 a12 ] := [  CSL  SNL ] [ a11 a12 ] [  CSR -SNR ]
!&gt;    [  0  a22 ]    [ -SNL  CSL ] [ a21 a22 ] [  SNR  CSR ]
!&gt;
!&gt;    [ b11 b12 ] := [  CSL  SNL ] [ b11 b12 ] [  CSR -SNR ]
!&gt;    [  0  b22 ]    [ -SNL  CSL ] [  0  b22 ] [  SNR  CSR ],
!&gt;
!&gt; 2) if the pencil (A,B) has a pair of complex conjugate eigenvalues,
!&gt;    then
!&gt;
!&gt;    [ a11 a12 ] := [  CSL  SNL ] [ a11 a12 ] [  CSR -SNR ]
!&gt;    [ a21 a22 ]    [ -SNL  CSL ] [ a21 a22 ] [  SNR  CSR ]
!&gt;
!&gt;    [ b11  0  ] := [  CSL  SNL ] [ b11 b12 ] [  CSR -SNR ]
!&gt;    [  0  b22 ]    [ -SNL  CSL ] [  0  b22 ] [  SNR  CSR ]
!&gt;
!&gt;    where b11 &gt;= b22 &gt; 0.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL array, dimension (LDA, 2)
!&gt;          On entry, the 2 x 2 matrix A.
!&gt;          On exit, A is overwritten by the ``A-part'' of the
!&gt;          generalized Schur form.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          THe leading dimension of the array A.  LDA &gt;= 2.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, 2)
!&gt;          On entry, the upper triangular 2 x 2 matrix B.
!&gt;          On exit, B is overwritten by the ``B-part'' of the
!&gt;          generalized Schur form.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          THe leading dimension of the array B.  LDB &gt;= 2.
!&gt; </pre>
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is REAL array, dimension (2)
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is REAL array, dimension (2)
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (2)
!&gt;          (ALPHAR(k)+i*ALPHAI(k))/BETA(k) are the eigenvalues of the
!&gt;          pencil (A,B), k=1,2, i = sqrt(-1).  Note that BETA(k) may
!&gt;          be zero.
!&gt; </pre>
<p><i>CSL</i></p>

<pre>!&gt;          CSL is REAL
!&gt;          The cosine of the left rotation matrix.
!&gt; </pre>
<p><i>SNL</i></p>

<pre>!&gt;          SNL is REAL
!&gt;          The sine of the left rotation matrix.
!&gt; </pre>
<p><i>CSR</i></p>

<pre>!&gt;          CSR is REAL
!&gt;          The cosine of the right rotation matrix.
!&gt; </pre>
<p><i>SNR</i></p>

<pre>!&gt;          SNR is REAL
!&gt;          The sine of the right rotation matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
