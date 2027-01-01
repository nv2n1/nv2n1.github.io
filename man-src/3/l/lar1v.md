---
title: "lar1v(3)"
name: "lar1v"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lar1v/"
description: "lar1v – lar1v: step in larrv, hence stemr & stegr"
---

<p>lar1v – lar1v: step in larrv, hence stemr &amp; stegr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clar1v (n, b1, bn, lambda, d, l, ld, lld, pivmin, gaptol, z, wantnc, negcnt, ztz, mingma, r, isuppz, nrminv, resid, rqcorr, work) CLAR1V computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI. subroutine dlar1v (n, b1, bn, lambda, d, l, ld, lld, pivmin, gaptol, z, wantnc, negcnt, ztz, mingma, r, isuppz, nrminv, resid, rqcorr, work) DLAR1V computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI. subroutine slar1v (n, b1, bn, lambda, d, l, ld, lld, pivmin, gaptol, z, wantnc, negcnt, ztz, mingma, r, isuppz, nrminv, resid, rqcorr, work) SLAR1V computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI. subroutine zlar1v (n, b1, bn, lambda, d, l, ld, lld, pivmin, gaptol, z, wantnc, negcnt, ztz, mingma, r, isuppz, nrminv, resid, rqcorr, work) ZLAR1V computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI.</p> <h2>Function Documentation</h2> <h3>subroutine clar1v (integer n, integer b1, integer bn, real lambda, real, dimension( * ) d, real, dimension( * ) l, real, dimension( * ) ld, real, dimension( * ) lld, real pivmin, real gaptol, complex, dimension( * ) z, logical wantnc, integer negcnt, real ztz, real mingma, integer r, integer, dimension( * ) isuppz, real nrminv, real resid, real rqcorr, real, dimension( * ) work)</h3>
<p><b>CLAR1V</b> computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAR1V computes the (scaled) r-th column of the inverse of
!&gt; the sumbmatrix in rows B1 through BN of the tridiagonal matrix
!&gt; L D L**T - sigma I. When sigma is close to an eigenvalue, the
!&gt; computed vector is an accurate eigenvector. Usually, r corresponds
!&gt; to the index where the eigenvector is largest in magnitude.
!&gt; The following steps accomplish this computation :
!&gt; (a) Stationary qd transform,  L D L**T - sigma I = L(+) D(+) L(+)**T,
!&gt; (b) Progressive qd transform, L D L**T - sigma I = U(-) D(-) U(-)**T,
!&gt; (c) Computation of the diagonal elements of the inverse of
!&gt;     L D L**T - sigma I by combining the above transforms, and choosing
!&gt;     r as the index where the diagonal of the inverse is (one of the)
!&gt;     largest in magnitude.
!&gt; (d) Computation of the (scaled) r-th column of the inverse using the
!&gt;     twisted factorization obtained by combining the top part of the
!&gt;     the stationary and the bottom part of the progressive transform.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix L D L**T.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is INTEGER
!&gt;           First index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>BN</i></p>

<pre>!&gt;          BN is INTEGER
!&gt;           Last index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>LAMBDA</i></p>

<pre>!&gt;          LAMBDA is REAL
!&gt;           The shift. In order to compute an accurate eigenvector,
!&gt;           LAMBDA should be a good approximation to an eigenvalue
!&gt;           of L D L**T.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is REAL array, dimension (N-1)
!&gt;           The (n-1) subdiagonal elements of the unit bidiagonal matrix
!&gt;           L, in elements 1 to N-1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;           The n diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LD</i></p>

<pre>!&gt;          LD is REAL array, dimension (N-1)
!&gt;           The n-1 elements L(i)*D(i).
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is REAL array, dimension (N-1)
!&gt;           The n-1 elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;           The minimum pivot in the Sturm sequence.
!&gt; </pre>
<p><i>GAPTOL</i></p>

<pre>!&gt;          GAPTOL is REAL
!&gt;           Tolerance that indicates when eigenvector entries are negligible
!&gt;           w.r.t. their contribution to the residual.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (N)
!&gt;           On input, all entries of Z must be set to 0.
!&gt;           On output, Z contains the (scaled) r-th column of the
!&gt;           inverse. The scaling is such that Z(R) equals 1.
!&gt; </pre>
<p><i>WANTNC</i></p>

<pre>!&gt;          WANTNC is LOGICAL
!&gt;           Specifies whether NEGCNT has to be computed.
!&gt; </pre>
<p><i>NEGCNT</i></p>

<pre>!&gt;          NEGCNT is INTEGER
!&gt;           If WANTNC is .TRUE. then NEGCNT = the number of pivots &lt; pivmin
!&gt;           in the  matrix factorization L D L**T, and NEGCNT = -1 otherwise.
!&gt; </pre>
<p><i>ZTZ</i></p>

<pre>!&gt;          ZTZ is REAL
!&gt;           The square of the 2-norm of Z.
!&gt; </pre>
<p><i>MINGMA</i></p>

<pre>!&gt;          MINGMA is REAL
!&gt;           The reciprocal of the largest (in magnitude) diagonal
!&gt;           element of the inverse of L D L**T - sigma I.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is INTEGER
!&gt;           The twist index for the twisted factorization used to
!&gt;           compute Z.
!&gt;           On input, 0 &lt;= R &lt;= N. If R is input as 0, R is set to
!&gt;           the index where (L D L**T - sigma I)^{-1} is largest
!&gt;           in magnitude. If 1 &lt;= R &lt;= N, R is unchanged.
!&gt;           On output, R contains the twist index used to compute Z.
!&gt;           Ideally, R designates the position of the maximum entry in the
!&gt;           eigenvector.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension (2)
!&gt;           The support of the vector in Z, i.e., the vector Z is
!&gt;           nonzero only in elements ISUPPZ(1) through ISUPPZ( 2 ).
!&gt; </pre>
<p><i>NRMINV</i></p>

<pre>!&gt;          NRMINV is REAL
!&gt;           NRMINV = 1/SQRT( ZTZ )
!&gt; </pre>
<p><i>RESID</i></p>

<pre>!&gt;          RESID is REAL
!&gt;           The residual of the FP vector.
!&gt;           RESID = ABS( MINGMA )/SQRT( ZTZ )
!&gt; </pre>
<p><i>RQCORR</i></p>

<pre>!&gt;          RQCORR is REAL
!&gt;           The Rayleigh Quotient correction to LAMBDA.
!&gt;           RQCORR = MINGMA*TMP
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine dlar1v (integer n, integer b1, integer bn, double precision lambda, double precision, dimension( * ) d, double precision, dimension( * ) l, double precision, dimension( * ) ld, double precision, dimension( * ) lld, double precision pivmin, double precision gaptol, double precision, dimension( * ) z, logical wantnc, integer negcnt, double precision ztz, double precision mingma, integer r, integer, dimension( * ) isuppz, double precision nrminv, double precision resid, double precision rqcorr, double precision, dimension( * ) work)</h3>
<p><b>DLAR1V</b> computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAR1V computes the (scaled) r-th column of the inverse of
!&gt; the sumbmatrix in rows B1 through BN of the tridiagonal matrix
!&gt; L D L**T - sigma I. When sigma is close to an eigenvalue, the
!&gt; computed vector is an accurate eigenvector. Usually, r corresponds
!&gt; to the index where the eigenvector is largest in magnitude.
!&gt; The following steps accomplish this computation :
!&gt; (a) Stationary qd transform,  L D L**T - sigma I = L(+) D(+) L(+)**T,
!&gt; (b) Progressive qd transform, L D L**T - sigma I = U(-) D(-) U(-)**T,
!&gt; (c) Computation of the diagonal elements of the inverse of
!&gt;     L D L**T - sigma I by combining the above transforms, and choosing
!&gt;     r as the index where the diagonal of the inverse is (one of the)
!&gt;     largest in magnitude.
!&gt; (d) Computation of the (scaled) r-th column of the inverse using the
!&gt;     twisted factorization obtained by combining the top part of the
!&gt;     the stationary and the bottom part of the progressive transform.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix L D L**T.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is INTEGER
!&gt;           First index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>BN</i></p>

<pre>!&gt;          BN is INTEGER
!&gt;           Last index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>LAMBDA</i></p>

<pre>!&gt;          LAMBDA is DOUBLE PRECISION
!&gt;           The shift. In order to compute an accurate eigenvector,
!&gt;           LAMBDA should be a good approximation to an eigenvalue
!&gt;           of L D L**T.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is DOUBLE PRECISION array, dimension (N-1)
!&gt;           The (n-1) subdiagonal elements of the unit bidiagonal matrix
!&gt;           L, in elements 1 to N-1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;           The n diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LD</i></p>

<pre>!&gt;          LD is DOUBLE PRECISION array, dimension (N-1)
!&gt;           The n-1 elements L(i)*D(i).
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is DOUBLE PRECISION array, dimension (N-1)
!&gt;           The n-1 elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;           The minimum pivot in the Sturm sequence.
!&gt; </pre>
<p><i>GAPTOL</i></p>

<pre>!&gt;          GAPTOL is DOUBLE PRECISION
!&gt;           Tolerance that indicates when eigenvector entries are negligible
!&gt;           w.r.t. their contribution to the residual.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (N)
!&gt;           On input, all entries of Z must be set to 0.
!&gt;           On output, Z contains the (scaled) r-th column of the
!&gt;           inverse. The scaling is such that Z(R) equals 1.
!&gt; </pre>
<p><i>WANTNC</i></p>

<pre>!&gt;          WANTNC is LOGICAL
!&gt;           Specifies whether NEGCNT has to be computed.
!&gt; </pre>
<p><i>NEGCNT</i></p>

<pre>!&gt;          NEGCNT is INTEGER
!&gt;           If WANTNC is .TRUE. then NEGCNT = the number of pivots &lt; pivmin
!&gt;           in the  matrix factorization L D L**T, and NEGCNT = -1 otherwise.
!&gt; </pre>
<p><i>ZTZ</i></p>

<pre>!&gt;          ZTZ is DOUBLE PRECISION
!&gt;           The square of the 2-norm of Z.
!&gt; </pre>
<p><i>MINGMA</i></p>

<pre>!&gt;          MINGMA is DOUBLE PRECISION
!&gt;           The reciprocal of the largest (in magnitude) diagonal
!&gt;           element of the inverse of L D L**T - sigma I.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is INTEGER
!&gt;           The twist index for the twisted factorization used to
!&gt;           compute Z.
!&gt;           On input, 0 &lt;= R &lt;= N. If R is input as 0, R is set to
!&gt;           the index where (L D L**T - sigma I)^{-1} is largest
!&gt;           in magnitude. If 1 &lt;= R &lt;= N, R is unchanged.
!&gt;           On output, R contains the twist index used to compute Z.
!&gt;           Ideally, R designates the position of the maximum entry in the
!&gt;           eigenvector.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension (2)
!&gt;           The support of the vector in Z, i.e., the vector Z is
!&gt;           nonzero only in elements ISUPPZ(1) through ISUPPZ( 2 ).
!&gt; </pre>
<p><i>NRMINV</i></p>

<pre>!&gt;          NRMINV is DOUBLE PRECISION
!&gt;           NRMINV = 1/SQRT( ZTZ )
!&gt; </pre>
<p><i>RESID</i></p>

<pre>!&gt;          RESID is DOUBLE PRECISION
!&gt;           The residual of the FP vector.
!&gt;           RESID = ABS( MINGMA )/SQRT( ZTZ )
!&gt; </pre>
<p><i>RQCORR</i></p>

<pre>!&gt;          RQCORR is DOUBLE PRECISION
!&gt;           The Rayleigh Quotient correction to LAMBDA.
!&gt;           RQCORR = MINGMA*TMP
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slar1v (integer n, integer b1, integer bn, real lambda, real, dimension( * ) d, real, dimension( * ) l, real, dimension( * ) ld, real, dimension( * ) lld, real pivmin, real gaptol, real, dimension( * ) z, logical wantnc, integer negcnt, real ztz, real mingma, integer r, integer, dimension( * ) isuppz, real nrminv, real resid, real rqcorr, real, dimension( * ) work)</h3>
<p><b>SLAR1V</b> computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAR1V computes the (scaled) r-th column of the inverse of
!&gt; the sumbmatrix in rows B1 through BN of the tridiagonal matrix
!&gt; L D L**T - sigma I. When sigma is close to an eigenvalue, the
!&gt; computed vector is an accurate eigenvector. Usually, r corresponds
!&gt; to the index where the eigenvector is largest in magnitude.
!&gt; The following steps accomplish this computation :
!&gt; (a) Stationary qd transform,  L D L**T - sigma I = L(+) D(+) L(+)**T,
!&gt; (b) Progressive qd transform, L D L**T - sigma I = U(-) D(-) U(-)**T,
!&gt; (c) Computation of the diagonal elements of the inverse of
!&gt;     L D L**T - sigma I by combining the above transforms, and choosing
!&gt;     r as the index where the diagonal of the inverse is (one of the)
!&gt;     largest in magnitude.
!&gt; (d) Computation of the (scaled) r-th column of the inverse using the
!&gt;     twisted factorization obtained by combining the top part of the
!&gt;     the stationary and the bottom part of the progressive transform.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix L D L**T.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is INTEGER
!&gt;           First index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>BN</i></p>

<pre>!&gt;          BN is INTEGER
!&gt;           Last index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>LAMBDA</i></p>

<pre>!&gt;          LAMBDA is REAL
!&gt;           The shift. In order to compute an accurate eigenvector,
!&gt;           LAMBDA should be a good approximation to an eigenvalue
!&gt;           of L D L**T.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is REAL array, dimension (N-1)
!&gt;           The (n-1) subdiagonal elements of the unit bidiagonal matrix
!&gt;           L, in elements 1 to N-1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;           The n diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LD</i></p>

<pre>!&gt;          LD is REAL array, dimension (N-1)
!&gt;           The n-1 elements L(i)*D(i).
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is REAL array, dimension (N-1)
!&gt;           The n-1 elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;           The minimum pivot in the Sturm sequence.
!&gt; </pre>
<p><i>GAPTOL</i></p>

<pre>!&gt;          GAPTOL is REAL
!&gt;           Tolerance that indicates when eigenvector entries are negligible
!&gt;           w.r.t. their contribution to the residual.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (N)
!&gt;           On input, all entries of Z must be set to 0.
!&gt;           On output, Z contains the (scaled) r-th column of the
!&gt;           inverse. The scaling is such that Z(R) equals 1.
!&gt; </pre>
<p><i>WANTNC</i></p>

<pre>!&gt;          WANTNC is LOGICAL
!&gt;           Specifies whether NEGCNT has to be computed.
!&gt; </pre>
<p><i>NEGCNT</i></p>

<pre>!&gt;          NEGCNT is INTEGER
!&gt;           If WANTNC is .TRUE. then NEGCNT = the number of pivots &lt; pivmin
!&gt;           in the  matrix factorization L D L**T, and NEGCNT = -1 otherwise.
!&gt; </pre>
<p><i>ZTZ</i></p>

<pre>!&gt;          ZTZ is REAL
!&gt;           The square of the 2-norm of Z.
!&gt; </pre>
<p><i>MINGMA</i></p>

<pre>!&gt;          MINGMA is REAL
!&gt;           The reciprocal of the largest (in magnitude) diagonal
!&gt;           element of the inverse of L D L**T - sigma I.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is INTEGER
!&gt;           The twist index for the twisted factorization used to
!&gt;           compute Z.
!&gt;           On input, 0 &lt;= R &lt;= N. If R is input as 0, R is set to
!&gt;           the index where (L D L**T - sigma I)^{-1} is largest
!&gt;           in magnitude. If 1 &lt;= R &lt;= N, R is unchanged.
!&gt;           On output, R contains the twist index used to compute Z.
!&gt;           Ideally, R designates the position of the maximum entry in the
!&gt;           eigenvector.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension (2)
!&gt;           The support of the vector in Z, i.e., the vector Z is
!&gt;           nonzero only in elements ISUPPZ(1) through ISUPPZ( 2 ).
!&gt; </pre>
<p><i>NRMINV</i></p>

<pre>!&gt;          NRMINV is REAL
!&gt;           NRMINV = 1/SQRT( ZTZ )
!&gt; </pre>
<p><i>RESID</i></p>

<pre>!&gt;          RESID is REAL
!&gt;           The residual of the FP vector.
!&gt;           RESID = ABS( MINGMA )/SQRT( ZTZ )
!&gt; </pre>
<p><i>RQCORR</i></p>

<pre>!&gt;          RQCORR is REAL
!&gt;           The Rayleigh Quotient correction to LAMBDA.
!&gt;           RQCORR = MINGMA*TMP
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine zlar1v (integer n, integer b1, integer bn, double precision lambda, double precision, dimension( * ) d, double precision, dimension( * ) l, double precision, dimension( * ) ld, double precision, dimension( * ) lld, double precision pivmin, double precision gaptol, complex*16, dimension( * ) z, logical wantnc, integer negcnt, double precision ztz, double precision mingma, integer r, integer, dimension( * ) isuppz, double precision nrminv, double precision resid, double precision rqcorr, double precision, dimension( * ) work)</h3>
<p><b>ZLAR1V</b> computes the (scaled) r-th column of the inverse of the submatrix in rows b1 through bn of the tridiagonal matrix LDLT - λI.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAR1V computes the (scaled) r-th column of the inverse of
!&gt; the sumbmatrix in rows B1 through BN of the tridiagonal matrix
!&gt; L D L**T - sigma I. When sigma is close to an eigenvalue, the
!&gt; computed vector is an accurate eigenvector. Usually, r corresponds
!&gt; to the index where the eigenvector is largest in magnitude.
!&gt; The following steps accomplish this computation :
!&gt; (a) Stationary qd transform,  L D L**T - sigma I = L(+) D(+) L(+)**T,
!&gt; (b) Progressive qd transform, L D L**T - sigma I = U(-) D(-) U(-)**T,
!&gt; (c) Computation of the diagonal elements of the inverse of
!&gt;     L D L**T - sigma I by combining the above transforms, and choosing
!&gt;     r as the index where the diagonal of the inverse is (one of the)
!&gt;     largest in magnitude.
!&gt; (d) Computation of the (scaled) r-th column of the inverse using the
!&gt;     twisted factorization obtained by combining the top part of the
!&gt;     the stationary and the bottom part of the progressive transform.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix L D L**T.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is INTEGER
!&gt;           First index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>BN</i></p>

<pre>!&gt;          BN is INTEGER
!&gt;           Last index of the submatrix of L D L**T.
!&gt; </pre>
<p><i>LAMBDA</i></p>

<pre>!&gt;          LAMBDA is DOUBLE PRECISION
!&gt;           The shift. In order to compute an accurate eigenvector,
!&gt;           LAMBDA should be a good approximation to an eigenvalue
!&gt;           of L D L**T.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is DOUBLE PRECISION array, dimension (N-1)
!&gt;           The (n-1) subdiagonal elements of the unit bidiagonal matrix
!&gt;           L, in elements 1 to N-1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;           The n diagonal elements of the diagonal matrix D.
!&gt; </pre>
<p><i>LD</i></p>

<pre>!&gt;          LD is DOUBLE PRECISION array, dimension (N-1)
!&gt;           The n-1 elements L(i)*D(i).
!&gt; </pre>
<p><i>LLD</i></p>

<pre>!&gt;          LLD is DOUBLE PRECISION array, dimension (N-1)
!&gt;           The n-1 elements L(i)*L(i)*D(i).
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;           The minimum pivot in the Sturm sequence.
!&gt; </pre>
<p><i>GAPTOL</i></p>

<pre>!&gt;          GAPTOL is DOUBLE PRECISION
!&gt;           Tolerance that indicates when eigenvector entries are negligible
!&gt;           w.r.t. their contribution to the residual.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (N)
!&gt;           On input, all entries of Z must be set to 0.
!&gt;           On output, Z contains the (scaled) r-th column of the
!&gt;           inverse. The scaling is such that Z(R) equals 1.
!&gt; </pre>
<p><i>WANTNC</i></p>

<pre>!&gt;          WANTNC is LOGICAL
!&gt;           Specifies whether NEGCNT has to be computed.
!&gt; </pre>
<p><i>NEGCNT</i></p>

<pre>!&gt;          NEGCNT is INTEGER
!&gt;           If WANTNC is .TRUE. then NEGCNT = the number of pivots &lt; pivmin
!&gt;           in the  matrix factorization L D L**T, and NEGCNT = -1 otherwise.
!&gt; </pre>
<p><i>ZTZ</i></p>

<pre>!&gt;          ZTZ is DOUBLE PRECISION
!&gt;           The square of the 2-norm of Z.
!&gt; </pre>
<p><i>MINGMA</i></p>

<pre>!&gt;          MINGMA is DOUBLE PRECISION
!&gt;           The reciprocal of the largest (in magnitude) diagonal
!&gt;           element of the inverse of L D L**T - sigma I.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is INTEGER
!&gt;           The twist index for the twisted factorization used to
!&gt;           compute Z.
!&gt;           On input, 0 &lt;= R &lt;= N. If R is input as 0, R is set to
!&gt;           the index where (L D L**T - sigma I)^{-1} is largest
!&gt;           in magnitude. If 1 &lt;= R &lt;= N, R is unchanged.
!&gt;           On output, R contains the twist index used to compute Z.
!&gt;           Ideally, R designates the position of the maximum entry in the
!&gt;           eigenvector.
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension (2)
!&gt;           The support of the vector in Z, i.e., the vector Z is
!&gt;           nonzero only in elements ISUPPZ(1) through ISUPPZ( 2 ).
!&gt; </pre>
<p><i>NRMINV</i></p>

<pre>!&gt;          NRMINV is DOUBLE PRECISION
!&gt;           NRMINV = 1/SQRT( ZTZ )
!&gt; </pre>
<p><i>RESID</i></p>

<pre>!&gt;          RESID is DOUBLE PRECISION
!&gt;           The residual of the FP vector.
!&gt;           RESID = ABS( MINGMA )/SQRT( ZTZ )
!&gt; </pre>
<p><i>RQCORR</i></p>

<pre>!&gt;          RQCORR is DOUBLE PRECISION
!&gt;           The Rayleigh Quotient correction to LAMBDA.
!&gt;           RQCORR = MINGMA*TMP
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
