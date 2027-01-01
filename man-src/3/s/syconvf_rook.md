---
title: "syconvf_rook(3)"
name: "syconvf_rook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syconvf_rook/"
description: "syconvf_rook – syconvf_rook: convert to/from hetrf_rook to hetrf_rk format"
---

<p>syconvf_rook – syconvf_rook: convert to/from hetrf_rook to hetrf_rk format</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine csyconvf_rook (uplo, way, n, a, lda, e, ipiv, info) CSYCONVF_ROOK subroutine dsyconvf_rook (uplo, way, n, a, lda, e, ipiv, info) DSYCONVF_ROOK subroutine ssyconvf_rook (uplo, way, n, a, lda, e, ipiv, info) SSYCONVF_ROOK subroutine zsyconvf_rook (uplo, way, n, a, lda, e, ipiv, info) ZSYCONVF_ROOK</p> <h2>Function Documentation</h2> <h3>subroutine csyconvf_rook (character uplo, character way, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CSYCONVF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; CSYCONVF_ROOK converts the factorization output format used in
!&gt; CSYTRF_ROOK provided on entry in parameter A into the factorization
!&gt; output format used in CSYTRF_RK (or CSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. IPIV format for CSYTRF_ROOK and
!&gt; CSYTRF_RK (or CSYTRF_BK) is the same and is not converted.
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; CSYCONVF_ROOK performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in CSYTRF_RK
!&gt; (or CSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in CSYTRF_ROOK that is stored
!&gt; on exit in parameter A. IPIV format for CSYTRF_ROOK and
!&gt; CSYTRF_RK (or CSYTRF_BK) is the same and is not converted.
!&gt;
!&gt; CSYCONVF_ROOK can also convert in Hermitian matrix case, i.e. between
!&gt; formats used in CHETRF_ROOK and CHETRF_RK (or CHETRF_BK).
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
!&gt;          CSYTRF_ROOK:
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
!&gt;          CSYTRF_ROOK:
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
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D as determined:
!&gt;          1) by CSYTRF_ROOK, if WAY ='C';
!&gt;          2) by CSYTRF_RK (or CSYTRF_BK), if WAY ='R'.
!&gt;          The IPIV format is the same for all these routines.
!&gt;
!&gt;          On exit, is not changed.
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
!&gt; </pre> <h3>subroutine dsyconvf_rook (character uplo, character way, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DSYCONVF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; DSYCONVF_ROOK converts the factorization output format used in
!&gt; DSYTRF_ROOK provided on entry in parameter A into the factorization
!&gt; output format used in DSYTRF_RK (or DSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. IPIV format for DSYTRF_ROOK and
!&gt; DSYTRF_RK (or DSYTRF_BK) is the same and is not converted.
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; DSYCONVF_ROOK performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in DSYTRF_RK
!&gt; (or DSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in DSYTRF_ROOK that is stored
!&gt; on exit in parameter A. IPIV format for DSYTRF_ROOK and
!&gt; DSYTRF_RK (or DSYTRF_BK) is the same and is not converted.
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
!&gt;          DSYTRF_ROOK:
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
!&gt;          DSYTRF_ROOK:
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
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D as determined:
!&gt;          1) by DSYTRF_ROOK, if WAY ='C';
!&gt;          2) by DSYTRF_RK (or DSYTRF_BK), if WAY ='R'.
!&gt;          The IPIV format is the same for all these routines.
!&gt;
!&gt;          On exit, is not changed.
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
!&gt; </pre> <h3>subroutine ssyconvf_rook (character uplo, character way, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SSYCONVF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; SSYCONVF_ROOK converts the factorization output format used in
!&gt; SSYTRF_ROOK provided on entry in parameter A into the factorization
!&gt; output format used in SSYTRF_RK (or SSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. IPIV format for SSYTRF_ROOK and
!&gt; SSYTRF_RK (or SSYTRF_BK) is the same and is not converted.
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; SSYCONVF_ROOK performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in SSYTRF_RK
!&gt; (or SSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in SSYTRF_ROOK that is stored
!&gt; on exit in parameter A. IPIV format for SSYTRF_ROOK and
!&gt; SSYTRF_RK (or SSYTRF_BK) is the same and is not converted.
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
!&gt;          SSYTRF_ROOK:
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
!&gt;          SSYTRF_ROOK:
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
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D as determined:
!&gt;          1) by SSYTRF_ROOK, if WAY ='C';
!&gt;          2) by SSYTRF_RK (or SSYTRF_BK), if WAY ='R'.
!&gt;          The IPIV format is the same for all these routines.
!&gt;
!&gt;          On exit, is not changed.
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
!&gt; </pre> <h3>subroutine zsyconvf_rook (character uplo, character way, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) e, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZSYCONVF_ROOK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt; If parameter WAY = 'C':
!&gt; ZSYCONVF_ROOK converts the factorization output format used in
!&gt; ZSYTRF_ROOK provided on entry in parameter A into the factorization
!&gt; output format used in ZSYTRF_RK (or ZSYTRF_BK) that is stored
!&gt; on exit in parameters A and E. IPIV format for ZSYTRF_ROOK and
!&gt; ZSYTRF_RK (or ZSYTRF_BK) is the same and is not converted.
!&gt;
!&gt; If parameter WAY = 'R':
!&gt; ZSYCONVF_ROOK performs the conversion in reverse direction, i.e.
!&gt; converts the factorization output format used in ZSYTRF_RK
!&gt; (or ZSYTRF_BK) provided on entry in parameters A and E into
!&gt; the factorization output format used in ZSYTRF_ROOK that is stored
!&gt; on exit in parameter A. IPIV format for ZSYTRF_ROOK and
!&gt; ZSYTRF_RK (or ZSYTRF_BK) is the same and is not converted.
!&gt;
!&gt; ZSYCONVF_ROOK can also convert in Hermitian matrix case, i.e. between
!&gt; formats used in ZHETRF_ROOK and ZHETRF_RK (or ZHETRF_BK).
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
!&gt;          ZSYTRF_ROOK:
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
!&gt;          ZSYTRF_ROOK:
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
!&gt;          On entry, details of the interchanges and the block
!&gt;          structure of D as determined:
!&gt;          1) by ZSYTRF_ROOK, if WAY ='C';
!&gt;          2) by ZSYTRF_RK (or ZSYTRF_BK), if WAY ='R'.
!&gt;          The IPIV format is the same for all these routines.
!&gt;
!&gt;          On exit, is not changed.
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
