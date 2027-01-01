---
title: "hsein(3)"
name: "hsein"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hsein/"
description: "hsein – hsein: Hessenberg inverse iteration for eigvec"
---

<p>hsein – hsein: Hessenberg inverse iteration for eigvec</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chsein (side, eigsrc, initv, select, n, h, ldh, w, vl, ldvl, vr, ldvr, mm, m, work, rwork, ifaill, ifailr, info) CHSEIN subroutine dhsein (side, eigsrc, initv, select, n, h, ldh, wr, wi, vl, ldvl, vr, ldvr, mm, m, work, ifaill, ifailr, info) DHSEIN subroutine shsein (side, eigsrc, initv, select, n, h, ldh, wr, wi, vl, ldvl, vr, ldvr, mm, m, work, ifaill, ifailr, info) SHSEIN subroutine zhsein (side, eigsrc, initv, select, n, h, ldh, w, vl, ldvl, vr, ldvr, mm, m, work, rwork, ifaill, ifailr, info) ZHSEIN</p> <h2>Function Documentation</h2> <h3>subroutine chsein (character side, character eigsrc, character initv, logical, dimension( * ) select, integer n, complex, dimension( ldh, * ) h, integer ldh, complex, dimension( * ) w, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, complex, dimension( * ) work, real, dimension( * ) rwork, integer, dimension( * ) ifaill, integer, dimension( * ) ifailr, integer info)</h3>
<p><b>CHSEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHSEIN uses inverse iteration to find specified right and/or left
!&gt; eigenvectors of a complex upper Hessenberg matrix H.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of the matrix H
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;              H * x = w * x,     y**h * H = w * y**h
!&gt;
!&gt; where y**h denotes the conjugate transpose of the vector y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>EIGSRC</i></p>

<pre>!&gt;          EIGSRC is CHARACTER*1
!&gt;          Specifies the source of eigenvalues supplied in W:
!&gt;          = 'Q': the eigenvalues were found using CHSEQR; thus, if
!&gt;                 H has zero subdiagonal elements, and so is
!&gt;                 block-triangular, then the j-th eigenvalue can be
!&gt;                 assumed to be an eigenvalue of the block containing
!&gt;                 the j-th row/column.  This property allows CHSEIN to
!&gt;                 perform inverse iteration on just one diagonal block.
!&gt;          = 'N': no assumptions are made on the correspondence
!&gt;                 between eigenvalues and diagonal blocks.  In this
!&gt;                 case, CHSEIN must always perform inverse iteration
!&gt;                 using the whole matrix H.
!&gt; </pre>
<p><i>INITV</i></p>

<pre>!&gt;          INITV is CHARACTER*1
!&gt;          = 'N': no initial vectors are supplied;
!&gt;          = 'U': user-supplied initial vectors are stored in the arrays
!&gt;                 VL and/or VR.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          Specifies the eigenvectors to be computed. To select the
!&gt;          eigenvector corresponding to the eigenvalue W(j),
!&gt;          SELECT(j) must be set to .TRUE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt;          If a NaN is detected in H, the routine will return with INFO=-6.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;          On entry, the eigenvalues of H.
!&gt;          On exit, the real parts of W may have been altered since
!&gt;          close eigenvalues are perturbed slightly in searching for
!&gt;          independent eigenvectors.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'L' or 'B', VL must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          left eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column in which the eigenvector will be
!&gt;          stored.
!&gt;          On exit, if SIDE = 'L' or 'B', the left eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VL, in the same order as their eigenvalues.
!&gt;          If SIDE = 'R', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= max(1,N) if SIDE = 'L' or 'B'; LDVL &gt;= 1 otherwise.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'R' or 'B', VR must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          right eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column in which the eigenvector will be
!&gt;          stored.
!&gt;          On exit, if SIDE = 'R' or 'B', the right eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VR, in the same order as their eigenvalues.
!&gt;          If SIDE = 'L', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= max(1,N) if SIDE = 'R' or 'B'; LDVR &gt;= 1 otherwise.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR required to
!&gt;          store the eigenvectors (= the number of .TRUE. elements in
!&gt;          SELECT).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>IFAILL</i></p>

<pre>!&gt;          IFAILL is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'L' or 'B', IFAILL(i) = j &gt; 0 if the left
!&gt;          eigenvector in the i-th column of VL (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILL(i) = 0 if the
!&gt;          eigenvector converged satisfactorily.
!&gt;          If SIDE = 'R', IFAILL is not referenced.
!&gt; </pre>
<p><i>IFAILR</i></p>

<pre>!&gt;          IFAILR is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'R' or 'B', IFAILR(i) = j &gt; 0 if the right
!&gt;          eigenvector in the i-th column of VR (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILR(i) = 0 if the
!&gt;          eigenvector converged satisfactorily.
!&gt;          If SIDE = 'L', IFAILR is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, i is the number of eigenvectors which
!&gt;                failed to converge; see IFAILL and IFAILR for further
!&gt;                details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x|+|y|.
!&gt; </pre> <h3>subroutine dhsein (character side, character eigsrc, character initv, logical, dimension( * ) select, integer n, double precision, dimension( ldh, * ) h, integer ldh, double precision, dimension( * ) wr, double precision, dimension( * ) wi, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, double precision, dimension( * ) work, integer, dimension( * ) ifaill, integer, dimension( * ) ifailr, integer info)</h3>
<p><b>DHSEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DHSEIN uses inverse iteration to find specified right and/or left
!&gt; eigenvectors of a real upper Hessenberg matrix H.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of the matrix H
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;              H * x = w * x,     y**h * H = w * y**h
!&gt;
!&gt; where y**h denotes the conjugate transpose of the vector y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>EIGSRC</i></p>

<pre>!&gt;          EIGSRC is CHARACTER*1
!&gt;          Specifies the source of eigenvalues supplied in (WR,WI):
!&gt;          = 'Q': the eigenvalues were found using DHSEQR; thus, if
!&gt;                 H has zero subdiagonal elements, and so is
!&gt;                 block-triangular, then the j-th eigenvalue can be
!&gt;                 assumed to be an eigenvalue of the block containing
!&gt;                 the j-th row/column.  This property allows DHSEIN to
!&gt;                 perform inverse iteration on just one diagonal block.
!&gt;          = 'N': no assumptions are made on the correspondence
!&gt;                 between eigenvalues and diagonal blocks.  In this
!&gt;                 case, DHSEIN must always perform inverse iteration
!&gt;                 using the whole matrix H.
!&gt; </pre>
<p><i>INITV</i></p>

<pre>!&gt;          INITV is CHARACTER*1
!&gt;          = 'N': no initial vectors are supplied;
!&gt;          = 'U': user-supplied initial vectors are stored in the arrays
!&gt;                 VL and/or VR.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          Specifies the eigenvectors to be computed. To select the
!&gt;          real eigenvector corresponding to a real eigenvalue WR(j),
!&gt;          SELECT(j) must be set to .TRUE.. To select the complex
!&gt;          eigenvector corresponding to a complex eigenvalue
!&gt;          (WR(j),WI(j)), with complex conjugate (WR(j+1),WI(j+1)),
!&gt;          either SELECT(j) or SELECT(j+1) or both must be set to
!&gt;          .TRUE.; then on exit SELECT(j) is .TRUE. and SELECT(j+1) is
!&gt;          .FALSE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt;          If a NaN is detected in H, the routine will return with INFO=-6.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          On entry, the real and imaginary parts of the eigenvalues of
!&gt;          H; a complex conjugate pair of eigenvalues must be stored in
!&gt;          consecutive elements of WR and WI.
!&gt;          On exit, WR may have been altered since close eigenvalues
!&gt;          are perturbed slightly in searching for independent
!&gt;          eigenvectors.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'L' or 'B', VL must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          left eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column(s) in which the eigenvector will
!&gt;          be stored.
!&gt;          On exit, if SIDE = 'L' or 'B', the left eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VL, in the same order as their eigenvalues. A
!&gt;          complex eigenvector corresponding to a complex eigenvalue is
!&gt;          stored in two consecutive columns, the first holding the real
!&gt;          part and the second the imaginary part.
!&gt;          If SIDE = 'R', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= max(1,N) if SIDE = 'L' or 'B'; LDVL &gt;= 1 otherwise.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'R' or 'B', VR must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          right eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column(s) in which the eigenvector will
!&gt;          be stored.
!&gt;          On exit, if SIDE = 'R' or 'B', the right eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VR, in the same order as their eigenvalues. A
!&gt;          complex eigenvector corresponding to a complex eigenvalue is
!&gt;          stored in two consecutive columns, the first holding the real
!&gt;          part and the second the imaginary part.
!&gt;          If SIDE = 'L', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= max(1,N) if SIDE = 'R' or 'B'; LDVR &gt;= 1 otherwise.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR required to
!&gt;          store the eigenvectors; each selected real eigenvector
!&gt;          occupies one column and each selected complex eigenvector
!&gt;          occupies two columns.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension ((N+2)*N)
!&gt; </pre>
<p><i>IFAILL</i></p>

<pre>!&gt;          IFAILL is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'L' or 'B', IFAILL(i) = j &gt; 0 if the left
!&gt;          eigenvector in the i-th column of VL (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILL(i) = 0 if the
!&gt;          eigenvector converged satisfactorily. If the i-th and (i+1)th
!&gt;          columns of VL hold a complex eigenvector, then IFAILL(i) and
!&gt;          IFAILL(i+1) are set to the same value.
!&gt;          If SIDE = 'R', IFAILL is not referenced.
!&gt; </pre>
<p><i>IFAILR</i></p>

<pre>!&gt;          IFAILR is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'R' or 'B', IFAILR(i) = j &gt; 0 if the right
!&gt;          eigenvector in the i-th column of VR (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILR(i) = 0 if the
!&gt;          eigenvector converged satisfactorily. If the i-th and (i+1)th
!&gt;          columns of VR hold a complex eigenvector, then IFAILR(i) and
!&gt;          IFAILR(i+1) are set to the same value.
!&gt;          If SIDE = 'L', IFAILR is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, i is the number of eigenvectors which
!&gt;                failed to converge; see IFAILL and IFAILR for further
!&gt;                details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x|+|y|.
!&gt; </pre> <h3>subroutine shsein (character side, character eigsrc, character initv, logical, dimension( * ) select, integer n, real, dimension( ldh, * ) h, integer ldh, real, dimension( * ) wr, real, dimension( * ) wi, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, real, dimension( * ) work, integer, dimension( * ) ifaill, integer, dimension( * ) ifailr, integer info)</h3>
<p><b>SHSEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SHSEIN uses inverse iteration to find specified right and/or left
!&gt; eigenvectors of a real upper Hessenberg matrix H.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of the matrix H
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;              H * x = w * x,     y**h * H = w * y**h
!&gt;
!&gt; where y**h denotes the conjugate transpose of the vector y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>EIGSRC</i></p>

<pre>!&gt;          EIGSRC is CHARACTER*1
!&gt;          Specifies the source of eigenvalues supplied in (WR,WI):
!&gt;          = 'Q': the eigenvalues were found using SHSEQR; thus, if
!&gt;                 H has zero subdiagonal elements, and so is
!&gt;                 block-triangular, then the j-th eigenvalue can be
!&gt;                 assumed to be an eigenvalue of the block containing
!&gt;                 the j-th row/column.  This property allows SHSEIN to
!&gt;                 perform inverse iteration on just one diagonal block.
!&gt;          = 'N': no assumptions are made on the correspondence
!&gt;                 between eigenvalues and diagonal blocks.  In this
!&gt;                 case, SHSEIN must always perform inverse iteration
!&gt;                 using the whole matrix H.
!&gt; </pre>
<p><i>INITV</i></p>

<pre>!&gt;          INITV is CHARACTER*1
!&gt;          = 'N': no initial vectors are supplied;
!&gt;          = 'U': user-supplied initial vectors are stored in the arrays
!&gt;                 VL and/or VR.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          Specifies the eigenvectors to be computed. To select the
!&gt;          real eigenvector corresponding to a real eigenvalue WR(j),
!&gt;          SELECT(j) must be set to .TRUE.. To select the complex
!&gt;          eigenvector corresponding to a complex eigenvalue
!&gt;          (WR(j),WI(j)), with complex conjugate (WR(j+1),WI(j+1)),
!&gt;          either SELECT(j) or SELECT(j+1) or both must be set to
!&gt;          .TRUE.; then on exit SELECT(j) is .TRUE. and SELECT(j+1) is
!&gt;          .FALSE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt;          If a NaN is detected in H, the routine will return with INFO=-6.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (N)
!&gt;
!&gt;          On entry, the real and imaginary parts of the eigenvalues of
!&gt;          H; a complex conjugate pair of eigenvalues must be stored in
!&gt;          consecutive elements of WR and WI.
!&gt;          On exit, WR may have been altered since close eigenvalues
!&gt;          are perturbed slightly in searching for independent
!&gt;          eigenvectors.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'L' or 'B', VL must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          left eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column(s) in which the eigenvector will
!&gt;          be stored.
!&gt;          On exit, if SIDE = 'L' or 'B', the left eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VL, in the same order as their eigenvalues. A
!&gt;          complex eigenvector corresponding to a complex eigenvalue is
!&gt;          stored in two consecutive columns, the first holding the real
!&gt;          part and the second the imaginary part.
!&gt;          If SIDE = 'R', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= max(1,N) if SIDE = 'L' or 'B'; LDVL &gt;= 1 otherwise.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'R' or 'B', VR must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          right eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column(s) in which the eigenvector will
!&gt;          be stored.
!&gt;          On exit, if SIDE = 'R' or 'B', the right eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VR, in the same order as their eigenvalues. A
!&gt;          complex eigenvector corresponding to a complex eigenvalue is
!&gt;          stored in two consecutive columns, the first holding the real
!&gt;          part and the second the imaginary part.
!&gt;          If SIDE = 'L', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= max(1,N) if SIDE = 'R' or 'B'; LDVR &gt;= 1 otherwise.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR required to
!&gt;          store the eigenvectors; each selected real eigenvector
!&gt;          occupies one column and each selected complex eigenvector
!&gt;          occupies two columns.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension ((N+2)*N)
!&gt; </pre>
<p><i>IFAILL</i></p>

<pre>!&gt;          IFAILL is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'L' or 'B', IFAILL(i) = j &gt; 0 if the left
!&gt;          eigenvector in the i-th column of VL (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILL(i) = 0 if the
!&gt;          eigenvector converged satisfactorily. If the i-th and (i+1)th
!&gt;          columns of VL hold a complex eigenvector, then IFAILL(i) and
!&gt;          IFAILL(i+1) are set to the same value.
!&gt;          If SIDE = 'R', IFAILL is not referenced.
!&gt; </pre>
<p><i>IFAILR</i></p>

<pre>!&gt;          IFAILR is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'R' or 'B', IFAILR(i) = j &gt; 0 if the right
!&gt;          eigenvector in the i-th column of VR (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILR(i) = 0 if the
!&gt;          eigenvector converged satisfactorily. If the i-th and (i+1)th
!&gt;          columns of VR hold a complex eigenvector, then IFAILR(i) and
!&gt;          IFAILR(i+1) are set to the same value.
!&gt;          If SIDE = 'L', IFAILR is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, i is the number of eigenvectors which
!&gt;                failed to converge; see IFAILL and IFAILR for further
!&gt;                details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x|+|y|.
!&gt; </pre> <h3>subroutine zhsein (character side, character eigsrc, character initv, logical, dimension( * ) select, integer n, complex*16, dimension( ldh, * ) h, integer ldh, complex*16, dimension( * ) w, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer, dimension( * ) ifaill, integer, dimension( * ) ifailr, integer info)</h3>
<p><b>ZHSEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHSEIN uses inverse iteration to find specified right and/or left
!&gt; eigenvectors of a complex upper Hessenberg matrix H.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of the matrix H
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;              H * x = w * x,     y**h * H = w * y**h
!&gt;
!&gt; where y**h denotes the conjugate transpose of the vector y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>EIGSRC</i></p>

<pre>!&gt;          EIGSRC is CHARACTER*1
!&gt;          Specifies the source of eigenvalues supplied in W:
!&gt;          = 'Q': the eigenvalues were found using ZHSEQR; thus, if
!&gt;                 H has zero subdiagonal elements, and so is
!&gt;                 block-triangular, then the j-th eigenvalue can be
!&gt;                 assumed to be an eigenvalue of the block containing
!&gt;                 the j-th row/column.  This property allows ZHSEIN to
!&gt;                 perform inverse iteration on just one diagonal block.
!&gt;          = 'N': no assumptions are made on the correspondence
!&gt;                 between eigenvalues and diagonal blocks.  In this
!&gt;                 case, ZHSEIN must always perform inverse iteration
!&gt;                 using the whole matrix H.
!&gt; </pre>
<p><i>INITV</i></p>

<pre>!&gt;          INITV is CHARACTER*1
!&gt;          = 'N': no initial vectors are supplied;
!&gt;          = 'U': user-supplied initial vectors are stored in the arrays
!&gt;                 VL and/or VR.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          Specifies the eigenvectors to be computed. To select the
!&gt;          eigenvector corresponding to the eigenvalue W(j),
!&gt;          SELECT(j) must be set to .TRUE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt;          If a NaN is detected in H, the routine will return with INFO=-6.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;          On entry, the eigenvalues of H.
!&gt;          On exit, the real parts of W may have been altered since
!&gt;          close eigenvalues are perturbed slightly in searching for
!&gt;          independent eigenvectors.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'L' or 'B', VL must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          left eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column in which the eigenvector will be
!&gt;          stored.
!&gt;          On exit, if SIDE = 'L' or 'B', the left eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VL, in the same order as their eigenvalues.
!&gt;          If SIDE = 'R', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= max(1,N) if SIDE = 'L' or 'B'; LDVL &gt;= 1 otherwise.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,MM)
!&gt;          On entry, if INITV = 'U' and SIDE = 'R' or 'B', VR must
!&gt;          contain starting vectors for the inverse iteration for the
!&gt;          right eigenvectors; the starting vector for each eigenvector
!&gt;          must be in the same column in which the eigenvector will be
!&gt;          stored.
!&gt;          On exit, if SIDE = 'R' or 'B', the right eigenvectors
!&gt;          specified by SELECT will be stored consecutively in the
!&gt;          columns of VR, in the same order as their eigenvalues.
!&gt;          If SIDE = 'L', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= max(1,N) if SIDE = 'R' or 'B'; LDVR &gt;= 1 otherwise.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR required to
!&gt;          store the eigenvectors (= the number of .TRUE. elements in
!&gt;          SELECT).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>IFAILL</i></p>

<pre>!&gt;          IFAILL is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'L' or 'B', IFAILL(i) = j &gt; 0 if the left
!&gt;          eigenvector in the i-th column of VL (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILL(i) = 0 if the
!&gt;          eigenvector converged satisfactorily.
!&gt;          If SIDE = 'R', IFAILL is not referenced.
!&gt; </pre>
<p><i>IFAILR</i></p>

<pre>!&gt;          IFAILR is INTEGER array, dimension (MM)
!&gt;          If SIDE = 'R' or 'B', IFAILR(i) = j &gt; 0 if the right
!&gt;          eigenvector in the i-th column of VR (corresponding to the
!&gt;          eigenvalue w(j)) failed to converge; IFAILR(i) = 0 if the
!&gt;          eigenvector converged satisfactorily.
!&gt;          If SIDE = 'L', IFAILR is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, i is the number of eigenvectors which
!&gt;                failed to converge; see IFAILL and IFAILR for further
!&gt;                details.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x|+|y|.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
