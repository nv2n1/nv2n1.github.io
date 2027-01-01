---
title: "la_gbrpvgrw(3)"
name: "la_gbrpvgrw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_gbrpvgrw/"
description: "la_gbrpvgrw – la_gbrpvgrw: reciprocal pivot growth"
---

<p>la_gbrpvgrw – la_gbrpvgrw: reciprocal pivot growth</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function cla_gbrpvgrw (n, kl, ku, ncols, ab, ldab, afb, ldafb) CLA_GBRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix. double precision function dla_gbrpvgrw (n, kl, ku, ncols, ab, ldab, afb, ldafb) DLA_GBRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix. real function sla_gbrpvgrw (n, kl, ku, ncols, ab, ldab, afb, ldafb) SLA_GBRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix. double precision function zla_gbrpvgrw (n, kl, ku, ncols, ab, ldab, afb, ldafb) ZLA_GBRPVGRW computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix.</p> <h2>Function Documentation</h2> <h3>real function cla_gbrpvgrw (integer n, integer kl, integer ku, integer ncols, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldafb, * ) afb, integer ldafb)</h3>
<p><b>CLA_GBRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLA_GBRPVGRW computes the reciprocal pivot growth factor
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A.  NCOLS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by CGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dla_gbrpvgrw (integer n, integer kl, integer ku, integer ncols, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldafb, * ) afb, integer ldafb)</h3>
<p><b>DLA_GBRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLA_GBRPVGRW computes the reciprocal pivot growth factor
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A.  NCOLS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is DOUBLE PRECISION array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by DGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function sla_gbrpvgrw (integer n, integer kl, integer ku, integer ncols, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldafb, * ) afb, integer ldafb)</h3>
<p><b>SLA_GBRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLA_GBRPVGRW computes the reciprocal pivot growth factor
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A.  NCOLS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is REAL array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by SGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_gbrpvgrw (integer n, integer kl, integer ku, integer ncols, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldafb, * ) afb, integer ldafb)</h3>
<p><b>ZLA_GBRPVGRW</b> computes the reciprocal pivot growth factor norm(A)/norm(U) for a general banded matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLA_GBRPVGRW computes the reciprocal pivot growth factor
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
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NCOLS</i></p>

<pre>!&gt;          NCOLS is INTEGER
!&gt;     The number of columns of the matrix A.  NCOLS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX*16 array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by ZGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
