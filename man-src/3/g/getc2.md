---
title: "getc2(3)"
name: "getc2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getc2/"
description: "getc2 – getc2: triangular factor, with complete pivoting"
---

<p>getc2 – getc2: triangular factor, with complete pivoting</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgetc2 (n, a, lda, ipiv, jpiv, info) CGETC2 computes the LU factorization with complete pivoting of the general n-by-n matrix. subroutine dgetc2 (n, a, lda, ipiv, jpiv, info) DGETC2 computes the LU factorization with complete pivoting of the general n-by-n matrix. subroutine sgetc2 (n, a, lda, ipiv, jpiv, info) SGETC2 computes the LU factorization with complete pivoting of the general n-by-n matrix. subroutine zgetc2 (n, a, lda, ipiv, jpiv, info) ZGETC2 computes the LU factorization with complete pivoting of the general n-by-n matrix.</p> <h2>Function Documentation</h2> <h3>subroutine cgetc2 (integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, integer info)</h3>
<p><b>CGETC2</b> computes the LU factorization with complete pivoting of the general n-by-n matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETC2 computes an LU factorization, using complete pivoting, of the
!&gt; n-by-n matrix A. The factorization has the form A = P * L * U * Q,
!&gt; where P and Q are permutation matrices, L is lower triangular with
!&gt; unit diagonal elements and U is upper triangular.
!&gt;
!&gt; This is a level 1 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the n-by-n matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U*Q; the unit diagonal elements of L are not stored.
!&gt;          If U(k, k) appears to be less than SMIN, U(k, k) is given the
!&gt;          value of SMIN, giving a nonsingular perturbed system.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1, N).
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0: successful exit
!&gt;           &gt; 0: if INFO = k, U(k, k) is likely to produce overflow if
!&gt;                one tries to solve for x in Ax = b. So U is perturbed
!&gt;                to avoid the overflow.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine dgetc2 (integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, integer info)</h3>
<p><b>DGETC2</b> computes the LU factorization with complete pivoting of the general n-by-n matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETC2 computes an LU factorization with complete pivoting of the
!&gt; n-by-n matrix A. The factorization has the form A = P * L * U * Q,
!&gt; where P and Q are permutation matrices, L is lower triangular with
!&gt; unit diagonal elements and U is upper triangular.
!&gt;
!&gt; This is the Level 2 BLAS algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the n-by-n matrix A to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U*Q; the unit diagonal elements of L are not stored.
!&gt;          If U(k, k) appears to be less than SMIN, U(k, k) is given the
!&gt;          value of SMIN, i.e., giving a nonsingular perturbed system.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension(N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension(N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0: successful exit
!&gt;           &gt; 0: if INFO = k, U(k, k) is likely to produce overflow if
!&gt;                we try to solve for x in Ax = b. So U is perturbed to
!&gt;                avoid the overflow.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine sgetc2 (integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, integer info)</h3>
<p><b>SGETC2</b> computes the LU factorization with complete pivoting of the general n-by-n matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETC2 computes an LU factorization with complete pivoting of the
!&gt; n-by-n matrix A. The factorization has the form A = P * L * U * Q,
!&gt; where P and Q are permutation matrices, L is lower triangular with
!&gt; unit diagonal elements and U is upper triangular.
!&gt;
!&gt; This is the Level 2 BLAS algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the n-by-n matrix A to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U*Q; the unit diagonal elements of L are not stored.
!&gt;          If U(k, k) appears to be less than SMIN, U(k, k) is given the
!&gt;          value of SMIN, i.e., giving a nonsingular perturbed system.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension(N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension(N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0: successful exit
!&gt;           &gt; 0: if INFO = k, U(k, k) is likely to produce overflow if
!&gt;                we try to solve for x in Ax = b. So U is perturbed to
!&gt;                avoid the overflow.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h3>subroutine zgetc2 (integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv, integer info)</h3>
<p><b>ZGETC2</b> computes the LU factorization with complete pivoting of the general n-by-n matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETC2 computes an LU factorization, using complete pivoting, of the
!&gt; n-by-n matrix A. The factorization has the form A = P * L * U * Q,
!&gt; where P and Q are permutation matrices, L is lower triangular with
!&gt; unit diagonal elements and U is upper triangular.
!&gt;
!&gt; This is a level 1 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the n-by-n matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U*Q; the unit diagonal elements of L are not stored.
!&gt;          If U(k, k) appears to be less than SMIN, U(k, k) is given the
!&gt;          value of SMIN, giving a nonsingular perturbed system.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1, N).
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0: successful exit
!&gt;           &gt; 0: if INFO = k, U(k, k) is likely to produce overflow if
!&gt;                one tries to solve for x in Ax = b. So U is perturbed
!&gt;                to avoid the overflow.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
