---
title: "laqr5(3)"
name: "laqr5"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqr5/"
description: "laqr5 – laqr5: step in hseqr"
---

<p>laqr5 – laqr5: step in hseqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqr5 (wantt, wantz, kacc22, n, ktop, kbot, nshfts, s, h, ldh, iloz, ihiz, z, ldz, v, ldv, u, ldu, nv, wv, ldwv, nh, wh, ldwh) CLAQR5 performs a single small-bulge multi-shift QR sweep. subroutine dlaqr5 (wantt, wantz, kacc22, n, ktop, kbot, nshfts, sr, si, h, ldh, iloz, ihiz, z, ldz, v, ldv, u, ldu, nv, wv, ldwv, nh, wh, ldwh) DLAQR5 performs a single small-bulge multi-shift QR sweep. subroutine slaqr5 (wantt, wantz, kacc22, n, ktop, kbot, nshfts, sr, si, h, ldh, iloz, ihiz, z, ldz, v, ldv, u, ldu, nv, wv, ldwv, nh, wh, ldwh) SLAQR5 performs a single small-bulge multi-shift QR sweep. subroutine zlaqr5 (wantt, wantz, kacc22, n, ktop, kbot, nshfts, s, h, ldh, iloz, ihiz, z, ldz, v, ldv, u, ldu, nv, wv, ldwv, nh, wh, ldwh) ZLAQR5 performs a single small-bulge multi-shift QR sweep.</p> <h2>Function Documentation</h2> <h3>subroutine claqr5 (logical wantt, logical wantz, integer kacc22, integer n, integer ktop, integer kbot, integer nshfts, complex, dimension( * ) s, complex, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( ldu, * ) u, integer ldu, integer nv, complex, dimension( ldwv, * ) wv, integer ldwv, integer nh, complex, dimension( ldwh, * ) wh, integer ldwh)</h3>
<p><b>CLAQR5</b> performs a single small-bulge multi-shift QR sweep.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLAQR5 called by CLAQR0 performs a
!&gt;    single small-bulge multi-shift QR sweep.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;             WANTT = .true. if the triangular Schur factor
!&gt;             is being computed.  WANTT is set to .false. otherwise.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;             WANTZ = .true. if the unitary Schur factor is being
!&gt;             computed.  WANTZ is set to .false. otherwise.
!&gt; </pre>
<p><i>KACC22</i></p>

<pre>!&gt;          KACC22 is INTEGER with value 0, 1, or 2.
!&gt;             Specifies the computation mode of far-from-diagonal
!&gt;             orthogonal updates.
!&gt;        = 0: CLAQR5 does not accumulate reflections and does not
!&gt;             use matrix-matrix multiply to update far-from-diagonal
!&gt;             matrix entries.
!&gt;        = 1: CLAQR5 accumulates reflections and uses matrix-matrix
!&gt;             multiply to update the far-from-diagonal matrix entries.
!&gt;        = 2: Same as KACC22 = 1. This option used to enable exploiting
!&gt;             the 2-by-2 structure during matrix multiplications, but
!&gt;             this is no longer supported.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;             N is the order of the Hessenberg matrix H upon which this
!&gt;             subroutine operates.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;             These are the first and last rows and columns of an
!&gt;             isolated diagonal block upon which the QR sweep is to be
!&gt;             applied. It is assumed without a check that
!&gt;                       either KTOP = 1  or   H(KTOP,KTOP-1) = 0
!&gt;             and
!&gt;                       either KBOT = N  or   H(KBOT+1,KBOT) = 0.
!&gt; </pre>
<p><i>NSHFTS</i></p>

<pre>!&gt;          NSHFTS is INTEGER
!&gt;             NSHFTS gives the number of simultaneous shifts.  NSHFTS
!&gt;             must be positive and even.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX array, dimension (NSHFTS)
!&gt;             S contains the shifts of origin that define the multi-
!&gt;             shift QR sweep.  On output S may be reordered.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;             On input H contains a Hessenberg matrix.  On output a
!&gt;             multi-shift QR sweep with shifts SR(J)+i*SI(J) is applied
!&gt;             to the isolated diagonal block in rows and columns KTOP
!&gt;             through KBOT.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;             LDH is the leading dimension of H just as declared in the
!&gt;             calling procedure.  LDH &gt;= MAX(1,N).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;             Specify the rows of Z to which transformations must be
!&gt;             applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,IHIZ)
!&gt;             If WANTZ = .TRUE., then the QR Sweep unitary
!&gt;             similarity transformation is accumulated into
!&gt;             Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;             If WANTZ = .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;             LDA is the leading dimension of Z just as declared in
!&gt;             the calling procedure. LDZ &gt;= N.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,NSHFTS/2)
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;             LDV is the leading dimension of V as declared in the
!&gt;             calling procedure.  LDV &gt;= 3.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX array, dimension (LDU,2*NSHFTS)
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;             LDU is the leading dimension of U just as declared in the
!&gt;             in the calling subroutine.  LDU &gt;= 2*NSHFTS.
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;             NV is the number of rows in WV agailable for workspace.
!&gt;             NV &gt;= 1.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is COMPLEX array, dimension (LDWV,2*NSHFTS)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;             LDWV is the leading dimension of WV as declared in the
!&gt;             in the calling subroutine.  LDWV &gt;= NV.
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;             NH is the number of columns in array WH available for
!&gt;             workspace. NH &gt;= 1.
!&gt; </pre>
<p><i>WH</i></p>

<pre>!&gt;          WH is COMPLEX array, dimension (LDWH,NH)
!&gt; </pre>
<p><i>LDWH</i></p>

<pre>!&gt;          LDWH is INTEGER
!&gt;             Leading dimension of WH just as declared in the
!&gt;             calling procedure.  LDWH &gt;= 2*NSHFTS.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang</p>

<p>Thijs Steel, Department of Computer science, KU Leuven, Belgium</p>
<p><b>References:</b></p>
<p>K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part I: Maintaining Well Focused Shifts, and Level 3 Performance, SIAM Journal of Matrix Analysis, volume 23, pages 929--947, 2002.</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang, Optimally packed chains of bulges in multishift QR algorithms. ACM Trans. Math. Softw. 40, 2, Article 12 (February 2014).</p> <h3>subroutine dlaqr5 (logical wantt, logical wantz, integer kacc22, integer n, integer ktop, integer kbot, integer nshfts, double precision, dimension( * ) sr, double precision, dimension( * ) si, double precision, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( ldu, * ) u, integer ldu, integer nv, double precision, dimension( ldwv, * ) wv, integer ldwv, integer nh, double precision, dimension( ldwh, * ) wh, integer ldwh)</h3>
<p><b>DLAQR5</b> performs a single small-bulge multi-shift QR sweep.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLAQR5, called by DLAQR0, performs a
!&gt;    single small-bulge multi-shift QR sweep.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;             WANTT = .true. if the quasi-triangular Schur factor
!&gt;             is being computed.  WANTT is set to .false. otherwise.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;             WANTZ = .true. if the orthogonal Schur factor is being
!&gt;             computed.  WANTZ is set to .false. otherwise.
!&gt; </pre>
<p><i>KACC22</i></p>

<pre>!&gt;          KACC22 is INTEGER with value 0, 1, or 2.
!&gt;             Specifies the computation mode of far-from-diagonal
!&gt;             orthogonal updates.
!&gt;        = 0: DLAQR5 does not accumulate reflections and does not
!&gt;             use matrix-matrix multiply to update far-from-diagonal
!&gt;             matrix entries.
!&gt;        = 1: DLAQR5 accumulates reflections and uses matrix-matrix
!&gt;             multiply to update the far-from-diagonal matrix entries.
!&gt;        = 2: Same as KACC22 = 1. This option used to enable exploiting
!&gt;             the 2-by-2 structure during matrix multiplications, but
!&gt;             this is no longer supported.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;             N is the order of the Hessenberg matrix H upon which this
!&gt;             subroutine operates.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;             These are the first and last rows and columns of an
!&gt;             isolated diagonal block upon which the QR sweep is to be
!&gt;             applied. It is assumed without a check that
!&gt;                       either KTOP = 1  or   H(KTOP,KTOP-1) = 0
!&gt;             and
!&gt;                       either KBOT = N  or   H(KBOT+1,KBOT) = 0.
!&gt; </pre>
<p><i>NSHFTS</i></p>

<pre>!&gt;          NSHFTS is INTEGER
!&gt;             NSHFTS gives the number of simultaneous shifts.  NSHFTS
!&gt;             must be positive and even.
!&gt; </pre>
<p><i>SR</i></p>

<pre>!&gt;          SR is DOUBLE PRECISION array, dimension (NSHFTS)
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is DOUBLE PRECISION array, dimension (NSHFTS)
!&gt;             SR contains the real parts and SI contains the imaginary
!&gt;             parts of the NSHFTS shifts of origin that define the
!&gt;             multi-shift QR sweep.  On output SR and SI may be
!&gt;             reordered.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;             On input H contains a Hessenberg matrix.  On output a
!&gt;             multi-shift QR sweep with shifts SR(J)+i*SI(J) is applied
!&gt;             to the isolated diagonal block in rows and columns KTOP
!&gt;             through KBOT.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;             LDH is the leading dimension of H just as declared in the
!&gt;             calling procedure.  LDH &gt;= MAX(1,N).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;             Specify the rows of Z to which transformations must be
!&gt;             applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,IHIZ)
!&gt;             If WANTZ = .TRUE., then the QR Sweep orthogonal
!&gt;             similarity transformation is accumulated into
!&gt;             Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;             If WANTZ = .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;             LDA is the leading dimension of Z just as declared in
!&gt;             the calling procedure. LDZ &gt;= N.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,NSHFTS/2)
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;             LDV is the leading dimension of V as declared in the
!&gt;             calling procedure.  LDV &gt;= 3.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is DOUBLE PRECISION array, dimension (LDU,2*NSHFTS)
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;             LDU is the leading dimension of U just as declared in the
!&gt;             in the calling subroutine.  LDU &gt;= 2*NSHFTS.
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;             NV is the number of rows in WV agailable for workspace.
!&gt;             NV &gt;= 1.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is DOUBLE PRECISION array, dimension (LDWV,2*NSHFTS)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;             LDWV is the leading dimension of WV as declared in the
!&gt;             in the calling subroutine.  LDWV &gt;= NV.
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;             NH is the number of columns in array WH available for
!&gt;             workspace. NH &gt;= 1.
!&gt; </pre>
<p><i>WH</i></p>

<pre>!&gt;          WH is DOUBLE PRECISION array, dimension (LDWH,NH)
!&gt; </pre>
<p><i>LDWH</i></p>

<pre>!&gt;          LDWH is INTEGER
!&gt;             Leading dimension of WH just as declared in the
!&gt;             calling procedure.  LDWH &gt;= 2*NSHFTS.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang</p>

<p>Thijs Steel, Department of Computer science, KU Leuven, Belgium</p>
<p><b>References:</b></p>
<p>K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part I: Maintaining Well Focused Shifts, and Level 3 Performance, SIAM Journal of Matrix Analysis, volume 23, pages 929--947, 2002.</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang, Optimally packed chains of bulges in multishift QR algorithms. ACM Trans. Math. Softw. 40, 2, Article 12 (February 2014).</p> <h3>subroutine slaqr5 (logical wantt, logical wantz, integer kacc22, integer n, integer ktop, integer kbot, integer nshfts, real, dimension( * ) sr, real, dimension( * ) si, real, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, real, dimension( ldz, * ) z, integer ldz, real, dimension( ldv, * ) v, integer ldv, real, dimension( ldu, * ) u, integer ldu, integer nv, real, dimension( ldwv, * ) wv, integer ldwv, integer nh, real, dimension( ldwh, * ) wh, integer ldwh)</h3>
<p><b>SLAQR5</b> performs a single small-bulge multi-shift QR sweep.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLAQR5, called by SLAQR0, performs a
!&gt;    single small-bulge multi-shift QR sweep.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;             WANTT = .true. if the quasi-triangular Schur factor
!&gt;             is being computed.  WANTT is set to .false. otherwise.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;             WANTZ = .true. if the orthogonal Schur factor is being
!&gt;             computed.  WANTZ is set to .false. otherwise.
!&gt; </pre>
<p><i>KACC22</i></p>

<pre>!&gt;          KACC22 is INTEGER with value 0, 1, or 2.
!&gt;             Specifies the computation mode of far-from-diagonal
!&gt;             orthogonal updates.
!&gt;        = 0: SLAQR5 does not accumulate reflections and does not
!&gt;             use matrix-matrix multiply to update far-from-diagonal
!&gt;             matrix entries.
!&gt;        = 1: SLAQR5 accumulates reflections and uses matrix-matrix
!&gt;             multiply to update the far-from-diagonal matrix entries.
!&gt;        = 2: Same as KACC22 = 1. This option used to enable exploiting
!&gt;             the 2-by-2 structure during matrix multiplications, but
!&gt;             this is no longer supported.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;             N is the order of the Hessenberg matrix H upon which this
!&gt;             subroutine operates.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;             These are the first and last rows and columns of an
!&gt;             isolated diagonal block upon which the QR sweep is to be
!&gt;             applied. It is assumed without a check that
!&gt;                       either KTOP = 1  or   H(KTOP,KTOP-1) = 0
!&gt;             and
!&gt;                       either KBOT = N  or   H(KBOT+1,KBOT) = 0.
!&gt; </pre>
<p><i>NSHFTS</i></p>

<pre>!&gt;          NSHFTS is INTEGER
!&gt;             NSHFTS gives the number of simultaneous shifts.  NSHFTS
!&gt;             must be positive and even.
!&gt; </pre>
<p><i>SR</i></p>

<pre>!&gt;          SR is REAL array, dimension (NSHFTS)
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is REAL array, dimension (NSHFTS)
!&gt;             SR contains the real parts and SI contains the imaginary
!&gt;             parts of the NSHFTS shifts of origin that define the
!&gt;             multi-shift QR sweep.  On output SR and SI may be
!&gt;             reordered.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;             On input H contains a Hessenberg matrix.  On output a
!&gt;             multi-shift QR sweep with shifts SR(J)+i*SI(J) is applied
!&gt;             to the isolated diagonal block in rows and columns KTOP
!&gt;             through KBOT.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;             LDH is the leading dimension of H just as declared in the
!&gt;             calling procedure.  LDH &gt;= MAX(1,N).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;             Specify the rows of Z to which transformations must be
!&gt;             applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,IHIZ)
!&gt;             If WANTZ = .TRUE., then the QR Sweep orthogonal
!&gt;             similarity transformation is accumulated into
!&gt;             Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;             If WANTZ = .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;             LDA is the leading dimension of Z just as declared in
!&gt;             the calling procedure. LDZ &gt;= N.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,NSHFTS/2)
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;             LDV is the leading dimension of V as declared in the
!&gt;             calling procedure.  LDV &gt;= 3.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is REAL array, dimension (LDU,2*NSHFTS)
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;             LDU is the leading dimension of U just as declared in the
!&gt;             in the calling subroutine.  LDU &gt;= 2*NSHFTS.
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;             NV is the number of rows in WV agailable for workspace.
!&gt;             NV &gt;= 1.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is REAL array, dimension (LDWV,2*NSHFTS)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;             LDWV is the leading dimension of WV as declared in the
!&gt;             in the calling subroutine.  LDWV &gt;= NV.
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;             NH is the number of columns in array WH available for
!&gt;             workspace. NH &gt;= 1.
!&gt; </pre>
<p><i>WH</i></p>

<pre>!&gt;          WH is REAL array, dimension (LDWH,NH)
!&gt; </pre>
<p><i>LDWH</i></p>

<pre>!&gt;          LDWH is INTEGER
!&gt;             Leading dimension of WH just as declared in the
!&gt;             calling procedure.  LDWH &gt;= 2*NSHFTS.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang</p>

<p>Thijs Steel, Department of Computer science, KU Leuven, Belgium</p>
<p><b>References:</b></p>
<p>K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part I: Maintaining Well Focused Shifts, and Level 3 Performance, SIAM Journal of Matrix Analysis, volume 23, pages 929--947, 2002.</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang, Optimally packed chains of bulges in multishift QR algorithms. ACM Trans. Math. Softw. 40, 2, Article 12 (February 2014).</p> <h3>subroutine zlaqr5 (logical wantt, logical wantz, integer kacc22, integer n, integer ktop, integer kbot, integer nshfts, complex*16, dimension( * ) s, complex*16, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( ldu, * ) u, integer ldu, integer nv, complex*16, dimension( ldwv, * ) wv, integer ldwv, integer nh, complex*16, dimension( ldwh, * ) wh, integer ldwh)</h3>
<p><b>ZLAQR5</b> performs a single small-bulge multi-shift QR sweep.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLAQR5, called by ZLAQR0, performs a
!&gt;    single small-bulge multi-shift QR sweep.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;             WANTT = .true. if the triangular Schur factor
!&gt;             is being computed.  WANTT is set to .false. otherwise.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;             WANTZ = .true. if the unitary Schur factor is being
!&gt;             computed.  WANTZ is set to .false. otherwise.
!&gt; </pre>
<p><i>KACC22</i></p>

<pre>!&gt;          KACC22 is INTEGER with value 0, 1, or 2.
!&gt;             Specifies the computation mode of far-from-diagonal
!&gt;             orthogonal updates.
!&gt;        = 0: ZLAQR5 does not accumulate reflections and does not
!&gt;             use matrix-matrix multiply to update far-from-diagonal
!&gt;             matrix entries.
!&gt;        = 1: ZLAQR5 accumulates reflections and uses matrix-matrix
!&gt;             multiply to update the far-from-diagonal matrix entries.
!&gt;        = 2: Same as KACC22 = 1. This option used to enable exploiting
!&gt;             the 2-by-2 structure during matrix multiplications, but
!&gt;             this is no longer supported.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;             N is the order of the Hessenberg matrix H upon which this
!&gt;             subroutine operates.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;             These are the first and last rows and columns of an
!&gt;             isolated diagonal block upon which the QR sweep is to be
!&gt;             applied. It is assumed without a check that
!&gt;                       either KTOP = 1  or   H(KTOP,KTOP-1) = 0
!&gt;             and
!&gt;                       either KBOT = N  or   H(KBOT+1,KBOT) = 0.
!&gt; </pre>
<p><i>NSHFTS</i></p>

<pre>!&gt;          NSHFTS is INTEGER
!&gt;             NSHFTS gives the number of simultaneous shifts.  NSHFTS
!&gt;             must be positive and even.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX*16 array, dimension (NSHFTS)
!&gt;             S contains the shifts of origin that define the multi-
!&gt;             shift QR sweep.  On output S may be reordered.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;             On input H contains a Hessenberg matrix.  On output a
!&gt;             multi-shift QR sweep with shifts SR(J)+i*SI(J) is applied
!&gt;             to the isolated diagonal block in rows and columns KTOP
!&gt;             through KBOT.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;             LDH is the leading dimension of H just as declared in the
!&gt;             calling procedure.  LDH &gt;= MAX(1,N).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;             Specify the rows of Z to which transformations must be
!&gt;             applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,IHIZ)
!&gt;             If WANTZ = .TRUE., then the QR Sweep unitary
!&gt;             similarity transformation is accumulated into
!&gt;             Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;             If WANTZ = .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;             LDA is the leading dimension of Z just as declared in
!&gt;             the calling procedure. LDZ &gt;= N.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,NSHFTS/2)
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;             LDV is the leading dimension of V as declared in the
!&gt;             calling procedure.  LDV &gt;= 3.
!&gt; </pre>
<p><i>U</i></p>

<pre>!&gt;          U is COMPLEX*16 array, dimension (LDU,2*NSHFTS)
!&gt; </pre>
<p><i>LDU</i></p>

<pre>!&gt;          LDU is INTEGER
!&gt;             LDU is the leading dimension of U just as declared in the
!&gt;             in the calling subroutine.  LDU &gt;= 2*NSHFTS.
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;             NV is the number of rows in WV agailable for workspace.
!&gt;             NV &gt;= 1.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is COMPLEX*16 array, dimension (LDWV,2*NSHFTS)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;             LDWV is the leading dimension of WV as declared in the
!&gt;             in the calling subroutine.  LDWV &gt;= NV.
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;             NH is the number of columns in array WH available for
!&gt;             workspace. NH &gt;= 1.
!&gt; </pre>
<p><i>WH</i></p>

<pre>!&gt;          WH is COMPLEX*16 array, dimension (LDWH,NH)
!&gt; </pre>
<p><i>LDWH</i></p>

<pre>!&gt;          LDWH is INTEGER
!&gt;             Leading dimension of WH just as declared in the
!&gt;             calling procedure.  LDWH &gt;= 2*NSHFTS.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang</p>

<p>Thijs Steel, Department of Computer science, KU Leuven, Belgium</p>
<p><b>References:</b></p>
<p>K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part I: Maintaining Well Focused Shifts, and Level 3 Performance, SIAM Journal of Matrix Analysis, volume 23, pages 929--947, 2002.</p>
<p>Lars Karlsson, Daniel Kressner, and Bruno Lang, Optimally packed chains of bulges in multishift QR algorithms. ACM Trans. Math. Softw. 40, 2, Article 12 (February 2014).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
