---
title: "gesc2(3)"
name: "gesc2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesc2/"
description: "gesc2 – gesc2: triangular solve using factor, with complete pivoting"
---

<p>gesc2 – gesc2: triangular solve using factor, with complete pivoting</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesc2 (n, a, lda, rhs, ipiv, jpiv, scale) CGESC2 solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2. subroutine dgesc2 (n, a, lda, rhs, ipiv, jpiv, scale) DGESC2 solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2. subroutine sgesc2 (n, a, lda, rhs, ipiv, jpiv, scale) SGESC2 solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2. subroutine zgesc2 (n, a, lda, rhs, ipiv, jpiv, scale) ZGESC2 solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2.</p> <h2>Function Documentation</h2> <h3>subroutine cgesc2 (integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) rhs, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, real scale)</h3>
<p><b>CGESC2</b> solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESC2 solves a system of linear equations
!&gt;
!&gt;           A * X = scale* RHS
!&gt;
!&gt; with a general N-by-N matrix A using the LU factorization with
!&gt; complete pivoting computed by CGETC2.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the  LU part of the factorization of the n-by-n
!&gt;          matrix A computed by CGETC2:  A = P * L * U * Q
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is COMPLEX array, dimension N.
!&gt;          On entry, the right hand side vector b.
!&gt;          On exit, the solution vector X.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;           On exit, SCALE contains the scale factor. SCALE is chosen
!&gt;           0 &lt;= SCALE &lt;= 1 to prevent overflow in the solution.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine dgesc2 (integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) rhs, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, double precision scale)</h3>
<p><b>DGESC2</b> solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESC2 solves a system of linear equations
!&gt;
!&gt;           A * X = scale* RHS
!&gt;
!&gt; with a general N-by-N matrix A using the LU factorization with
!&gt; complete pivoting computed by DGETC2.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the  LU part of the factorization of the n-by-n
!&gt;          matrix A computed by DGETC2:  A = P * L * U * Q
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is DOUBLE PRECISION array, dimension (N).
!&gt;          On entry, the right hand side vector b.
!&gt;          On exit, the solution vector X.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit, SCALE contains the scale factor. SCALE is chosen
!&gt;          0 &lt;= SCALE &lt;= 1 to prevent overflow in the solution.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine sgesc2 (integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) rhs, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, real scale)</h3>
<p><b>SGESC2</b> solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESC2 solves a system of linear equations
!&gt;
!&gt;           A * X = scale* RHS
!&gt;
!&gt; with a general N-by-N matrix A using the LU factorization with
!&gt; complete pivoting computed by SGETC2.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the  LU part of the factorization of the n-by-n
!&gt;          matrix A computed by SGETC2:  A = P * L * U * Q
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is REAL array, dimension (N).
!&gt;          On entry, the right hand side vector b.
!&gt;          On exit, the solution vector X.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;           On exit, SCALE contains the scale factor. SCALE is chosen
!&gt;           0 &lt;= SCALE &lt;= 1 to prevent overflow in the solution.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine zgesc2 (integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) rhs, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, double precision scale)</h3>
<p><b>ZGESC2</b> solves a system of linear equations using the LU factorization with complete pivoting computed by sgetc2.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGESC2 solves a system of linear equations
!&gt;
!&gt;           A * X = scale* RHS
!&gt;
!&gt; with a general N-by-N matrix A using the LU factorization with
!&gt; complete pivoting computed by ZGETC2.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the  LU part of the factorization of the n-by-n
!&gt;          matrix A computed by ZGETC2:  A = P * L * U * Q
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is COMPLEX*16 array, dimension N.
!&gt;          On entry, the right hand side vector b.
!&gt;          On exit, the solution vector X.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;           On exit, SCALE contains the scale factor. SCALE is chosen
!&gt;           0 &lt;= SCALE &lt;= 1 to prevent overflow in the solution.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
