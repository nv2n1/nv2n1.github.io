---
title: "laqr2(3)"
name: "laqr2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqr2/"
description: "laqr2 – laqr2: step in hseqr"
---

<p>laqr2 – laqr2: step in hseqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqr2 (wantt, wantz, n, ktop, kbot, nw, h, ldh, iloz, ihiz, z, ldz, ns, nd, sh, v, ldv, nh, t, ldt, nv, wv, ldwv, work, lwork) CLAQR2 performs the unitary similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation). subroutine dlaqr2 (wantt, wantz, n, ktop, kbot, nw, h, ldh, iloz, ihiz, z, ldz, ns, nd, sr, si, v, ldv, nh, t, ldt, nv, wv, ldwv, work, lwork) DLAQR2 performs the orthogonal similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation). subroutine slaqr2 (wantt, wantz, n, ktop, kbot, nw, h, ldh, iloz, ihiz, z, ldz, ns, nd, sr, si, v, ldv, nh, t, ldt, nv, wv, ldwv, work, lwork) SLAQR2 performs the orthogonal similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation). subroutine zlaqr2 (wantt, wantz, n, ktop, kbot, nw, h, ldh, iloz, ihiz, z, ldz, ns, nd, sh, v, ldv, nh, t, ldt, nv, wv, ldwv, work, lwork) ZLAQR2 performs the unitary similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation).</p> <h2>Function Documentation</h2> <h3>subroutine claqr2 (logical wantt, logical wantz, integer n, integer ktop, integer kbot, integer nw, complex, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, complex, dimension( ldz, * ) z, integer ldz, integer ns, integer nd, complex, dimension( * ) sh, complex, dimension( ldv, * ) v, integer ldv, integer nh, complex, dimension( ldt, * ) t, integer ldt, integer nv, complex, dimension( ldwv, * ) wv, integer ldwv, complex, dimension( * ) work, integer lwork)</h3>
<p><b>CLAQR2</b> performs the unitary similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLAQR2 is identical to CLAQR3 except that it avoids
!&gt;    recursion by calling CLAHQR instead of CLAQR4.
!&gt;
!&gt;    Aggressive early deflation:
!&gt;
!&gt;    This subroutine accepts as input an upper Hessenberg matrix
!&gt;    H and performs an unitary similarity transformation
!&gt;    designed to detect and deflate fully converged eigenvalues from
!&gt;    a trailing principal submatrix.  On output H has been over-
!&gt;    written by a new Hessenberg matrix that is a perturbation of
!&gt;    an unitary similarity transformation of H.  It is to be
!&gt;    hoped that the final version of H has many zero subdiagonal
!&gt;    entries.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          If .TRUE., then the Hessenberg matrix H is fully updated
!&gt;          so that the triangular Schur factor may be
!&gt;          computed (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then only enough of H is updated to preserve
!&gt;          the eigenvalues.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          If .TRUE., then the unitary matrix Z is updated so
!&gt;          so that the unitary Schur factor may be computed
!&gt;          (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then Z is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H and (if WANTZ is .TRUE.) the
!&gt;          order of the unitary matrix Z.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt;          It is assumed that either KTOP = 1 or H(KTOP,KTOP-1)=0.
!&gt;          KBOT and KTOP together determine an isolated block
!&gt;          along the diagonal of the Hessenberg matrix.
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;          It is assumed without a check that either
!&gt;          KBOT = N or H(KBOT+1,KBOT)=0.  KBOT and KTOP together
!&gt;          determine an isolated block along the diagonal of the
!&gt;          Hessenberg matrix.
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          Deflation window size.  1 &lt;= NW &lt;= (KBOT-KTOP+1).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;          On input the initial N-by-N section of H stores the
!&gt;          Hessenberg matrix undergoing aggressive early deflation.
!&gt;          On output H has been transformed by a unitary
!&gt;          similarity transformation, perturbed, and the returned
!&gt;          to Hessenberg form that (it is to be hoped) has some
!&gt;          zero subdiagonal entries.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          Leading dimension of H just as declared in the calling
!&gt;          subroutine.  N &lt;= LDH
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,N)
!&gt;          IF WANTZ is .TRUE., then on output, the unitary
!&gt;          similarity transformation mentioned above has been
!&gt;          accumulated into Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;          If WANTZ is .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of Z just as declared in the
!&gt;          calling subroutine.  1 &lt;= LDZ.
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The number of unconverged (ie approximate) eigenvalues
!&gt;          returned in SR and SI that may be used as shifts by the
!&gt;          calling subroutine.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          The number of converged eigenvalues uncovered by this
!&gt;          subroutine.
!&gt; </pre>
<p><i>SH</i></p>

<pre>!&gt;          SH is COMPLEX array, dimension (KBOT)
!&gt;          On output, approximate eigenvalues that may
!&gt;          be used for shifts are stored in SH(KBOT-ND-NS+1)
!&gt;          through SR(KBOT-ND).  Converged eigenvalues are
!&gt;          stored in SH(KBOT-ND+1) through SH(KBOT).
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,NW)
!&gt;          An NW-by-NW work array.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of V just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;          The number of columns of T.  NH &gt;= NW.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,NW)
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of T just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDT
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;          The number of rows of work array WV available for
!&gt;          workspace.  NV &gt;= NW.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is COMPLEX array, dimension (LDWV,NW)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;          The leading dimension of W just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LWORK)
!&gt;          On exit, WORK(1) is set to an estimate of the optimal value
!&gt;          of LWORK for the given values of N, NW, KTOP and KBOT.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the work array WORK.  LWORK = 2*NW
!&gt;          suffices, but greater efficiency may result from larger
!&gt;          values of LWORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; CLAQR2
!&gt;          only estimates the optimal workspace size for the given
!&gt;          values of N, NW, KTOP and KBOT.  The estimate is returned
!&gt;          in WORK(1).  No error message related to LWORK is issued
!&gt;          by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h3>subroutine dlaqr2 (logical wantt, logical wantz, integer n, integer ktop, integer kbot, integer nw, double precision, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, double precision, dimension( ldz, * ) z, integer ldz, integer ns, integer nd, double precision, dimension( * ) sr, double precision, dimension( * ) si, double precision, dimension( ldv, * ) v, integer ldv, integer nh, double precision, dimension( ldt, * ) t, integer ldt, integer nv, double precision, dimension( ldwv, * ) wv, integer ldwv, double precision, dimension( * ) work, integer lwork)</h3>
<p><b>DLAQR2</b> performs the orthogonal similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLAQR2 is identical to DLAQR3 except that it avoids
!&gt;    recursion by calling DLAHQR instead of DLAQR4.
!&gt;
!&gt;    Aggressive early deflation:
!&gt;
!&gt;    This subroutine accepts as input an upper Hessenberg matrix
!&gt;    H and performs an orthogonal similarity transformation
!&gt;    designed to detect and deflate fully converged eigenvalues from
!&gt;    a trailing principal submatrix.  On output H has been over-
!&gt;    written by a new Hessenberg matrix that is a perturbation of
!&gt;    an orthogonal similarity transformation of H.  It is to be
!&gt;    hoped that the final version of H has many zero subdiagonal
!&gt;    entries.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          If .TRUE., then the Hessenberg matrix H is fully updated
!&gt;          so that the quasi-triangular Schur factor may be
!&gt;          computed (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then only enough of H is updated to preserve
!&gt;          the eigenvalues.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          If .TRUE., then the orthogonal matrix Z is updated so
!&gt;          so that the orthogonal Schur factor may be computed
!&gt;          (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then Z is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H and (if WANTZ is .TRUE.) the
!&gt;          order of the orthogonal matrix Z.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt;          It is assumed that either KTOP = 1 or H(KTOP,KTOP-1)=0.
!&gt;          KBOT and KTOP together determine an isolated block
!&gt;          along the diagonal of the Hessenberg matrix.
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;          It is assumed without a check that either
!&gt;          KBOT = N or H(KBOT+1,KBOT)=0.  KBOT and KTOP together
!&gt;          determine an isolated block along the diagonal of the
!&gt;          Hessenberg matrix.
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          Deflation window size.  1 &lt;= NW &lt;= (KBOT-KTOP+1).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;          On input the initial N-by-N section of H stores the
!&gt;          Hessenberg matrix undergoing aggressive early deflation.
!&gt;          On output H has been transformed by an orthogonal
!&gt;          similarity transformation, perturbed, and the returned
!&gt;          to Hessenberg form that (it is to be hoped) has some
!&gt;          zero subdiagonal entries.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          Leading dimension of H just as declared in the calling
!&gt;          subroutine.  N &lt;= LDH
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,N)
!&gt;          IF WANTZ is .TRUE., then on output, the orthogonal
!&gt;          similarity transformation mentioned above has been
!&gt;          accumulated into Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;          If WANTZ is .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of Z just as declared in the
!&gt;          calling subroutine.  1 &lt;= LDZ.
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The number of unconverged (ie approximate) eigenvalues
!&gt;          returned in SR and SI that may be used as shifts by the
!&gt;          calling subroutine.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          The number of converged eigenvalues uncovered by this
!&gt;          subroutine.
!&gt; </pre>
<p><i>SR</i></p>

<pre>!&gt;          SR is DOUBLE PRECISION array, dimension (KBOT)
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is DOUBLE PRECISION array, dimension (KBOT)
!&gt;          On output, the real and imaginary parts of approximate
!&gt;          eigenvalues that may be used for shifts are stored in
!&gt;          SR(KBOT-ND-NS+1) through SR(KBOT-ND) and
!&gt;          SI(KBOT-ND-NS+1) through SI(KBOT-ND), respectively.
!&gt;          The real and imaginary parts of converged eigenvalues
!&gt;          are stored in SR(KBOT-ND+1) through SR(KBOT) and
!&gt;          SI(KBOT-ND+1) through SI(KBOT), respectively.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,NW)
!&gt;          An NW-by-NW work array.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of V just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;          The number of columns of T.  NH &gt;= NW.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,NW)
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of T just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDT
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;          The number of rows of work array WV available for
!&gt;          workspace.  NV &gt;= NW.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is DOUBLE PRECISION array, dimension (LDWV,NW)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;          The leading dimension of W just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt;          On exit, WORK(1) is set to an estimate of the optimal value
!&gt;          of LWORK for the given values of N, NW, KTOP and KBOT.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the work array WORK.  LWORK = 2*NW
!&gt;          suffices, but greater efficiency may result from larger
!&gt;          values of LWORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; DLAQR2
!&gt;          only estimates the optimal workspace size for the given
!&gt;          values of N, NW, KTOP and KBOT.  The estimate is returned
!&gt;          in WORK(1).  No error message related to LWORK is issued
!&gt;          by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h3>subroutine slaqr2 (logical wantt, logical wantz, integer n, integer ktop, integer kbot, integer nw, real, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, real, dimension( ldz, * ) z, integer ldz, integer ns, integer nd, real, dimension( * ) sr, real, dimension( * ) si, real, dimension( ldv, * ) v, integer ldv, integer nh, real, dimension( ldt, * ) t, integer ldt, integer nv, real, dimension( ldwv, * ) wv, integer ldwv, real, dimension( * ) work, integer lwork)</h3>
<p><b>SLAQR2</b> performs the orthogonal similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLAQR2 is identical to SLAQR3 except that it avoids
!&gt;    recursion by calling SLAHQR instead of SLAQR4.
!&gt;
!&gt;    Aggressive early deflation:
!&gt;
!&gt;    This subroutine accepts as input an upper Hessenberg matrix
!&gt;    H and performs an orthogonal similarity transformation
!&gt;    designed to detect and deflate fully converged eigenvalues from
!&gt;    a trailing principal submatrix.  On output H has been over-
!&gt;    written by a new Hessenberg matrix that is a perturbation of
!&gt;    an orthogonal similarity transformation of H.  It is to be
!&gt;    hoped that the final version of H has many zero subdiagonal
!&gt;    entries.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          If .TRUE., then the Hessenberg matrix H is fully updated
!&gt;          so that the quasi-triangular Schur factor may be
!&gt;          computed (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then only enough of H is updated to preserve
!&gt;          the eigenvalues.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          If .TRUE., then the orthogonal matrix Z is updated so
!&gt;          so that the orthogonal Schur factor may be computed
!&gt;          (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then Z is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H and (if WANTZ is .TRUE.) the
!&gt;          order of the orthogonal matrix Z.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt;          It is assumed that either KTOP = 1 or H(KTOP,KTOP-1)=0.
!&gt;          KBOT and KTOP together determine an isolated block
!&gt;          along the diagonal of the Hessenberg matrix.
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;          It is assumed without a check that either
!&gt;          KBOT = N or H(KBOT+1,KBOT)=0.  KBOT and KTOP together
!&gt;          determine an isolated block along the diagonal of the
!&gt;          Hessenberg matrix.
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          Deflation window size.  1 &lt;= NW &lt;= (KBOT-KTOP+1).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;          On input the initial N-by-N section of H stores the
!&gt;          Hessenberg matrix undergoing aggressive early deflation.
!&gt;          On output H has been transformed by an orthogonal
!&gt;          similarity transformation, perturbed, and the returned
!&gt;          to Hessenberg form that (it is to be hoped) has some
!&gt;          zero subdiagonal entries.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          Leading dimension of H just as declared in the calling
!&gt;          subroutine.  N &lt;= LDH
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,N)
!&gt;          IF WANTZ is .TRUE., then on output, the orthogonal
!&gt;          similarity transformation mentioned above has been
!&gt;          accumulated into Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;          If WANTZ is .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of Z just as declared in the
!&gt;          calling subroutine.  1 &lt;= LDZ.
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The number of unconverged (ie approximate) eigenvalues
!&gt;          returned in SR and SI that may be used as shifts by the
!&gt;          calling subroutine.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          The number of converged eigenvalues uncovered by this
!&gt;          subroutine.
!&gt; </pre>
<p><i>SR</i></p>

<pre>!&gt;          SR is REAL array, dimension (KBOT)
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is REAL array, dimension (KBOT)
!&gt;          On output, the real and imaginary parts of approximate
!&gt;          eigenvalues that may be used for shifts are stored in
!&gt;          SR(KBOT-ND-NS+1) through SR(KBOT-ND) and
!&gt;          SI(KBOT-ND-NS+1) through SI(KBOT-ND), respectively.
!&gt;          The real and imaginary parts of converged eigenvalues
!&gt;          are stored in SR(KBOT-ND+1) through SR(KBOT) and
!&gt;          SI(KBOT-ND+1) through SI(KBOT), respectively.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,NW)
!&gt;          An NW-by-NW work array.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of V just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;          The number of columns of T.  NH &gt;= NW.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,NW)
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of T just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDT
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;          The number of rows of work array WV available for
!&gt;          workspace.  NV &gt;= NW.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is REAL array, dimension (LDWV,NW)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;          The leading dimension of W just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt;          On exit, WORK(1) is set to an estimate of the optimal value
!&gt;          of LWORK for the given values of N, NW, KTOP and KBOT.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the work array WORK.  LWORK = 2*NW
!&gt;          suffices, but greater efficiency may result from larger
!&gt;          values of LWORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; SLAQR2
!&gt;          only estimates the optimal workspace size for the given
!&gt;          values of N, NW, KTOP and KBOT.  The estimate is returned
!&gt;          in WORK(1).  No error message related to LWORK is issued
!&gt;          by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h3>subroutine zlaqr2 (logical wantt, logical wantz, integer n, integer ktop, integer kbot, integer nw, complex*16, dimension( ldh, * ) h, integer ldh, integer iloz, integer ihiz, complex*16, dimension( ldz, * ) z, integer ldz, integer ns, integer nd, complex*16, dimension( * ) sh, complex*16, dimension( ldv, * ) v, integer ldv, integer nh, complex*16, dimension( ldt, * ) t, integer ldt, integer nv, complex*16, dimension( ldwv, * ) wv, integer ldwv, complex*16, dimension( * ) work, integer lwork)</h3>
<p><b>ZLAQR2</b> performs the unitary similarity transformation of a Hessenberg matrix to detect and deflate fully converged eigenvalues from a trailing principal submatrix (aggressive early deflation).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLAQR2 is identical to ZLAQR3 except that it avoids
!&gt;    recursion by calling ZLAHQR instead of ZLAQR4.
!&gt;
!&gt;    Aggressive early deflation:
!&gt;
!&gt;    ZLAQR2 accepts as input an upper Hessenberg matrix
!&gt;    H and performs an unitary similarity transformation
!&gt;    designed to detect and deflate fully converged eigenvalues from
!&gt;    a trailing principal submatrix.  On output H has been over-
!&gt;    written by a new Hessenberg matrix that is a perturbation of
!&gt;    an unitary similarity transformation of H.  It is to be
!&gt;    hoped that the final version of H has many zero subdiagonal
!&gt;    entries.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          If .TRUE., then the Hessenberg matrix H is fully updated
!&gt;          so that the triangular Schur factor may be
!&gt;          computed (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then only enough of H is updated to preserve
!&gt;          the eigenvalues.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          If .TRUE., then the unitary matrix Z is updated so
!&gt;          so that the unitary Schur factor may be computed
!&gt;          (in cooperation with the calling subroutine).
!&gt;          If .FALSE., then Z is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H and (if WANTZ is .TRUE.) the
!&gt;          order of the unitary matrix Z.
!&gt; </pre>
<p><i>KTOP</i></p>

<pre>!&gt;          KTOP is INTEGER
!&gt;          It is assumed that either KTOP = 1 or H(KTOP,KTOP-1)=0.
!&gt;          KBOT and KTOP together determine an isolated block
!&gt;          along the diagonal of the Hessenberg matrix.
!&gt; </pre>
<p><i>KBOT</i></p>

<pre>!&gt;          KBOT is INTEGER
!&gt;          It is assumed without a check that either
!&gt;          KBOT = N or H(KBOT+1,KBOT)=0.  KBOT and KTOP together
!&gt;          determine an isolated block along the diagonal of the
!&gt;          Hessenberg matrix.
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          Deflation window size.  1 &lt;= NW &lt;= (KBOT-KTOP+1).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;          On input the initial N-by-N section of H stores the
!&gt;          Hessenberg matrix undergoing aggressive early deflation.
!&gt;          On output H has been transformed by a unitary
!&gt;          similarity transformation, perturbed, and the returned
!&gt;          to Hessenberg form that (it is to be hoped) has some
!&gt;          zero subdiagonal entries.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          Leading dimension of H just as declared in the calling
!&gt;          subroutine.  N &lt;= LDH
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE.. 1 &lt;= ILOZ &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,N)
!&gt;          IF WANTZ is .TRUE., then on output, the unitary
!&gt;          similarity transformation mentioned above has been
!&gt;          accumulated into Z(ILOZ:IHIZ,ILOZ:IHIZ) from the right.
!&gt;          If WANTZ is .FALSE., then Z is unreferenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of Z just as declared in the
!&gt;          calling subroutine.  1 &lt;= LDZ.
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The number of unconverged (ie approximate) eigenvalues
!&gt;          returned in SR and SI that may be used as shifts by the
!&gt;          calling subroutine.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          The number of converged eigenvalues uncovered by this
!&gt;          subroutine.
!&gt; </pre>
<p><i>SH</i></p>

<pre>!&gt;          SH is COMPLEX*16 array, dimension (KBOT)
!&gt;          On output, approximate eigenvalues that may
!&gt;          be used for shifts are stored in SH(KBOT-ND-NS+1)
!&gt;          through SR(KBOT-ND).  Converged eigenvalues are
!&gt;          stored in SH(KBOT-ND+1) through SH(KBOT).
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,NW)
!&gt;          An NW-by-NW work array.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of V just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>NH</i></p>

<pre>!&gt;          NH is INTEGER
!&gt;          The number of columns of T.  NH &gt;= NW.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,NW)
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of T just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDT
!&gt; </pre>
<p><i>NV</i></p>

<pre>!&gt;          NV is INTEGER
!&gt;          The number of rows of work array WV available for
!&gt;          workspace.  NV &gt;= NW.
!&gt; </pre>
<p><i>WV</i></p>

<pre>!&gt;          WV is COMPLEX*16 array, dimension (LDWV,NW)
!&gt; </pre>
<p><i>LDWV</i></p>

<pre>!&gt;          LDWV is INTEGER
!&gt;          The leading dimension of W just as declared in the
!&gt;          calling subroutine.  NW &lt;= LDV
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LWORK)
!&gt;          On exit, WORK(1) is set to an estimate of the optimal value
!&gt;          of LWORK for the given values of N, NW, KTOP and KBOT.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the work array WORK.  LWORK = 2*NW
!&gt;          suffices, but greater efficiency may result from larger
!&gt;          values of LWORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; ZLAQR2
!&gt;          only estimates the optimal workspace size for the given
!&gt;          values of N, NW, KTOP and KBOT.  The estimate is returned
!&gt;          in WORK(1).  No error message related to LWORK is issued
!&gt;          by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
