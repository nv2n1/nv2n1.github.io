---
title: "syconvf(3)"
name: "syconvf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syconvf/"
description: "syconvf – syconvf: convert to/from hetrf to hetrf_rk format"
---

<p>syconvf – syconvf: convert to/from hetrf to hetrf_rk format</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine csyconvf (uplo, way, n, a, lda, e, ipiv, info) CSYCONVF subroutine dsyconvf (uplo, way, n, a, lda, e, ipiv, info) DSYCONVF subroutine ssyconvf (uplo, way, n, a, lda, e, ipiv, info) SSYCONVF subroutine zsyconvf (uplo, way, n, a, lda, e, ipiv, info) ZSYCONVF</p> <h2>Function Documentation</h2> <h3>subroutine csyconvf (character uplo, character way, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CSYCONVF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; CSYCONVF converts the factorization output format used in
!&gt; CSYTRF provided on entry in parameter A into the factorization
!&gt; output format used in CSYTRF_RK (or CSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in CSYTRF into
!&gt; the format used in CSYTRF_RK (or CSYTRF_BK).
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; CSYCONVF performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in CSYTRF_RK
!&gt; (or CSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in CSYTRF that is stored
!&gt; on exit in parameter A. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in CSYTRF_RK
!&gt; (or CSYTRF_BK) into the format used in CSYTRF.
!&gt;
!&gt; CSYCONVF can also convert in Hermitian matrix case, i.e. between
!&gt; formats used in CHETRF and CHETRF_RK (or CHETRF_BK).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix A.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          CSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          CSYTRF_RK or CSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          CSYTRF_RK or CSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          CSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, just a workspace.
!&gt;
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          On exit, is not changed
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in CSYTRF.
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in CSYTRF_RK
!&gt;          ( or CSYTRF_BK).
!&gt;
!&gt;          1) If WAY ='R':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in CSYTRF_RK
!&gt;          ( or CSYTRF_BK).
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in CSYTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine dsyconvf (character uplo, character way, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DSYCONVF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; DSYCONVF converts the factorization output format used in
!&gt; DSYTRF provided on entry in parameter A into the factorization
!&gt; output format used in DSYTRF_RK (or DSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in DSYTRF into
!&gt; the format used in DSYTRF_RK (or DSYTRF_BK).
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; DSYCONVF performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in DSYTRF_RK
!&gt; (or DSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in DSYTRF that is stored
!&gt; on exit in parameter A. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in DSYTRF_RK
!&gt; (or DSYTRF_BK) into the format used in DSYTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix A.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          DSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          DSYTRF_RK or DSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          DSYTRF_RK or DSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          DSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, just a workspace.
!&gt;
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          On exit, is not changed
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in DSYTRF.
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in DSYTRF_RK
!&gt;          ( or DSYTRF_BK).
!&gt;
!&gt;          1) If WAY ='R':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in DSYTRF_RK
!&gt;          ( or DSYTRF_BK).
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in DSYTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine ssyconvf (character uplo, character way, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SSYCONVF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; SSYCONVF converts the factorization output format used in
!&gt; SSYTRF provided on entry in parameter A into the factorization
!&gt; output format used in SSYTRF_RK (or SSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in SSYTRF into
!&gt; the format used in SSYTRF_RK (or SSYTRF_BK).
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; SSYCONVF performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in SSYTRF_RK
!&gt; (or SSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in SSYTRF that is stored
!&gt; on exit in parameter A. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in SSYTRF_RK
!&gt; (or SSYTRF_BK) into the format used in SSYTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix A.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          SSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          SSYTRF_RK or SSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          SSYTRF_RK or SSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          SSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, just a workspace.
!&gt;
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          On exit, is not changed
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in SSYTRF.
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in SSYTRF_RK
!&gt;          ( or SSYTRF_BK).
!&gt;
!&gt;          1) If WAY ='R':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in SSYTRF_RK
!&gt;          ( or SSYTRF_BK).
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in SSYTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine zsyconvf (character uplo, character way, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZSYCONVF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; ZSYCONVF converts the factorization output format used in
!&gt; ZSYTRF provided on entry in parameter A into the factorization
!&gt; output format used in ZSYTRF_RK (or ZSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in ZSYTRF into
!&gt; the format used in ZSYTRF_RK (or ZSYTRF_BK).
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; ZSYCONVF performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in ZSYTRF_RK
!&gt; (or ZSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in ZSYTRF that is stored
!&gt; on exit in parameter A. It also converts in place details of
!&gt; the interchanges stored in IPIV from the format used in ZSYTRF_RK
!&gt; (or ZSYTRF_BK) into the format used in ZSYTRF.
!&gt;
!&gt; ZSYCONVF can also convert in Hermitian matrix case, i.e. between
!&gt; formats used in ZHETRF and ZHETRF_RK (or ZHETRF_BK).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the details of the factorization are
!&gt;          stored as an upper or lower triangular matrix A.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>WAY</i></p>

<pre>!&gt;          WAY is CHARACTER*1
!&gt;          = 'C': Convert
!&gt;          = 'R': Revert
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          ZSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          ZSYTRF_RK or ZSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains factorization details in format used in
!&gt;          ZSYTRF_RK or ZSYTRF_BK:
!&gt;            a) ONLY diagonal elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A, i.e. D(k,k) = A(k,k);
!&gt;               (superdiagonal (or subdiagonal) elements of D
!&gt;                are stored on exit in array E), and
!&gt;            b) If UPLO = 'U': factor U in the superdiagonal part of A.
!&gt;               If UPLO = 'L': factor L in the subdiagonal part of A.
!&gt;
!&gt;          On exit, contains factorization details in format used in
!&gt;          ZSYTRF:
!&gt;            a) all elements of the symmetric block diagonal
!&gt;               matrix D on the diagonal of A and on superdiagonal
!&gt;               (or subdiagonal) of A, and
!&gt;            b) If UPLO = 'U': multipliers used to obtain factor U
!&gt;               in the superdiagonal part of A.
!&gt;               If UPLO = 'L': multipliers used to obtain factor L
!&gt;               in the superdiagonal part of A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;
!&gt;          On entry, just a workspace.
!&gt;
!&gt;          On exit, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i), i=2:N, E(1) is set to 0;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i), i=1:N-1, E(N) is set to 0.
!&gt;
!&gt;          2) If WAY = 'R':
!&gt;
!&gt;          On entry, contains the superdiagonal (or subdiagonal)
!&gt;          elements of the symmetric block diagonal matrix D
!&gt;          with 1-by-1 or 2-by-2 diagonal blocks, where
!&gt;          If UPLO = 'U': E(i) = D(i-1,i),i=2:N, E(1) not referenced;
!&gt;          If UPLO = 'L': E(i) = D(i+1,i),i=1:N-1, E(N) not referenced.
!&gt;
!&gt;          On exit, is not changed
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;
!&gt;          1) If WAY ='C':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in ZSYTRF.
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in ZSYTRF_RK
!&gt;          ( or ZSYTRF_BK).
!&gt;
!&gt;          1) If WAY ='R':
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D in the format used in ZSYTRF_RK
!&gt;          ( or ZSYTRF_BK).
!&gt;          On exit, details of the interchanges and the block
!&gt;          structure of D in the format used in ZSYTRF.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;  November 2017,  Igor Kozachenko,
!&gt;                  Computer Science Division,
!&gt;                  University of California, Berkeley
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
