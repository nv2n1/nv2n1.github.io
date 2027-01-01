---
title: "la_porpvgrw(3)"
name: "la_porpvgrw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_porpvgrw/"
description: "la_porpvgrw – la_porpvgrw: reciprocal pivot growth"
---

<p>la_porpvgrw – la_porpvgrw: reciprocal pivot growth</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function cla_porpvgrw (uplo, ncols, a, lda, af, ldaf, work) CLA_PORPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix. double precision function dla_porpvgrw (uplo, ncols, a, lda, af, ldaf, work) DLA_PORPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix. real function sla_porpvgrw (uplo, ncols, a, lda, af, ldaf, work) SLA_PORPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix. double precision function zla_porpvgrw (uplo, ncols, a, lda, af, ldaf, work) ZLA_PORPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix.</p> <h2>Function Documentation</h2> <h3>real function cla_porpvgrw (character*1 uplo, integer ncols, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, real, dimension( * ) work)</h3>
<p><b>CLA_PORPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; CLA_PORPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A. NCOLS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The triangular factor U or L from the Cholesky factorization
!&gt;     A = U**T*U or A = L*L**T, as computed by CPOTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dla_porpvgrw (character*1 uplo, integer ncols, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, double precision, dimension( * ) work)</h3>
<p><b>DLA_PORPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; DLA_PORPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A. NCOLS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;     The triangular factor U or L from the Cholesky factorization
!&gt;     A = U**T*U or A = L*L**T, as computed by DPOTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function sla_porpvgrw (character*1 uplo, integer ncols, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, real, dimension( * ) work)</h3>
<p><b>SLA_PORPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; SLA_PORPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A. NCOLS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;     The triangular factor U or L from the Cholesky factorization
!&gt;     A = U**T*U or A = L*L**T, as computed by SPOTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_porpvgrw (character*1 uplo, integer ncols, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, double precision, dimension( * ) work)</h3>
<p><b>ZLA_PORPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric or Hermitian positive-definite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; ZLA_PORPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A. NCOLS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The triangular factor U or L from the Cholesky factorization
!&gt;     A = U**T*U or A = L*L**T, as computed by ZPOTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
