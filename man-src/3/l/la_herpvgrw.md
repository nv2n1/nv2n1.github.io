---
title: "la_herpvgrw(3)"
name: "la_herpvgrw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_herpvgrw/"
description: "la_herpvgrw – la_herpvgrw: reciprocal pivot growth"
---

<p>la_herpvgrw – la_herpvgrw: reciprocal pivot growth</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function cla_herpvgrw (uplo, n, info, a, lda, af, ldaf, ipiv, work) CLA_HERPVGRW real function cla_syrpvgrw (uplo, n, info, a, lda, af, ldaf, ipiv, work) CLA_SYRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix. double precision function dla_syrpvgrw (uplo, n, info, a, lda, af, ldaf, ipiv, work) DLA_SYRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix. real function sla_syrpvgrw (uplo, n, info, a, lda, af, ldaf, ipiv, work) SLA_SYRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix. double precision function zla_herpvgrw (uplo, n, info, a, lda, af, ldaf, ipiv, work) ZLA_HERPVGRW double precision function zla_syrpvgrw (uplo, n, info, a, lda, af, ldaf, ipiv, work) ZLA_SYRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix.</p> <h2>Function Documentation</h2> <h3>real function cla_herpvgrw (character*1 uplo, integer n, integer info, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) work)</h3>
<p><b>CLA_HERPVGRW</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; CLA_HERPVGRW computes the reciprocal pivot growth factor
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;     The value of INFO returned from SSYTRF, .i.e., the pivot in
!&gt;     column INFO is exactly 0.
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
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CHETRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function cla_syrpvgrw (character*1 uplo, integer n, integer info, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) work)</h3>
<p><b>CLA_SYRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; CLA_SYRPVGRW computes the reciprocal pivot growth factor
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;     The value of INFO returned from CSYTRF, .i.e., the pivot in
!&gt;     column INFO is exactly 0.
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
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dla_syrpvgrw (character*1 uplo, integer n, integer info, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) work)</h3>
<p><b>DLA_SYRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; DLA_SYRPVGRW computes the reciprocal pivot growth factor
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;     The value of INFO returned from DSYTRF, .i.e., the pivot in
!&gt;     column INFO is exactly 0.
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
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by DSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by DSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function sla_syrpvgrw (character*1 uplo, integer n, integer info, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) work)</h3>
<p><b>SLA_SYRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; SLA_SYRPVGRW computes the reciprocal pivot growth factor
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;     The value of INFO returned from SSYTRF, .i.e., the pivot in
!&gt;     column INFO is exactly 0.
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
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by SSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by SSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_herpvgrw (character*1 uplo, integer n, integer info, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) work)</h3>
<p><b>ZLA_HERPVGRW</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; ZLA_HERPVGRW computes the reciprocal pivot growth factor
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;     The value of INFO returned from ZHETRF, .i.e., the pivot in
!&gt;     column INFO is exactly 0.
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
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by ZHETRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_syrpvgrw (character*1 uplo, integer n, integer info, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) work)</h3>
<p><b>ZLA_SYRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a symmetric indefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; ZLA_SYRPVGRW computes the reciprocal pivot growth factor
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
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;     The value of INFO returned from ZSYTRF, .i.e., the pivot in
!&gt;     column INFO is exactly 0.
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
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by ZSYTRF.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
