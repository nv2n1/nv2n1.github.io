---
title: "la_gerpvgrw(3)"
name: "la_gerpvgrw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_gerpvgrw/"
description: "la_gerpvgrw – la_gerpvgrw: reciprocal pivot growth"
---

<p>la_gerpvgrw – la_gerpvgrw: reciprocal pivot growth</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function cla_gerpvgrw (n, ncols, a, lda, af, ldaf) CLA_GERPVGRW multiplies a square real matrix by a complex matrix. double precision function dla_gerpvgrw (n, ncols, a, lda, af, ldaf) DLA_GERPVGRW real function sla_gerpvgrw (n, ncols, a, lda, af, ldaf) SLA_GERPVGRW double precision function zla_gerpvgrw (n, ncols, a, lda, af, ldaf) ZLA_GERPVGRW multiplies a square real matrix by a complex matrix.</p> <h2>Function Documentation</h2> <h3>real function cla_gerpvgrw (integer n, integer ncols, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf)</h3>
<p><b>CLA_GERPVGRW</b> multiplies a square real matrix by a complex matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; CLA_GERPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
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
!&gt;     The factors L and U from the factorization
!&gt;     A = P*L*U as computed by CGETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dla_gerpvgrw (integer n, integer ncols, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf)</h3>
<p><b>DLA_GERPVGRW</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; DLA_GERPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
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
!&gt;     The factors L and U from the factorization
!&gt;     A = P*L*U as computed by DGETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function sla_gerpvgrw (integer n, integer ncols, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf)</h3>
<p><b>SLA_GERPVGRW</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLA_GERPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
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
!&gt;     The factors L and U from the factorization
!&gt;     A = P*L*U as computed by SGETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_gerpvgrw (integer n, integer ncols, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf)</h3>
<p><b>ZLA_GERPVGRW</b> multiplies a square real matrix by a complex matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; ZLA_GERPVGRW computes the reciprocal pivot growth factor
!&gt; norm(A)/norm(U). The  norm is used. If this is
!&gt; much less than 1, the stability of the LU factorization of the
!&gt; (equilibrated) matrix A could be poor. This also means that the
!&gt; solution X, estimated condition numbers, and error bounds could be
!&gt; unreliable.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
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
!&gt;     The factors L and U from the factorization
!&gt;     A = P*L*U as computed by ZGETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
