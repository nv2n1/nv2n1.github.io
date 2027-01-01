---
title: "laqr4(3)"
name: "laqr4"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqr4/"
description: "laqr4 – laqr4: eig of Hessenberg, step in hseqr"
---

<p>laqr4 – laqr4: eig of Hessenberg, step in hseqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqr4 (wantt, wantz, n, ilo, ihi, h, ldh, w, iloz, ihiz, z, ldz, work, lwork, info) CLAQR4 computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition. subroutine dlaqr4 (wantt, wantz, n, ilo, ihi, h, ldh, wr, wi, iloz, ihiz, z, ldz, work, lwork, info) DLAQR4 computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition. subroutine slaqr4 (wantt, wantz, n, ilo, ihi, h, ldh, wr, wi, iloz, ihiz, z, ldz, work, lwork, info) SLAQR4 computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition. subroutine zlaqr4 (wantt, wantz, n, ilo, ihi, h, ldh, w, iloz, ihiz, z, ldz, work, lwork, info) ZLAQR4 computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition.</p> <h2>Function Documentation</h2> <h3>subroutine claqr4 (logical wantt, logical wantz, integer n, integer ilo, integer ihi, complex, dimension( ldh, * ) h, integer ldh, complex, dimension( * ) w, integer iloz, integer ihiz, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CLAQR4</b> computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLAQR4 implements one level of recursion for CLAQR0.
!&gt;    It is a complete implementation of the small bulge multi-shift
!&gt;    QR algorithm.  It may be called by CLAQR0 and, for large enough
!&gt;    deflation window size, it may be called by CLAQR3.  This
!&gt;    subroutine is identical to CLAQR0 except that it calls CLAQR2
!&gt;    instead of CLAQR3.
!&gt;
!&gt;    CLAQR4 computes the eigenvalues of a Hessenberg matrix H
!&gt;    and, optionally, the matrices T and Z from the Schur decomposition
!&gt;    H = Z T Z**H, where T is an upper triangular matrix (the
!&gt;    Schur form), and Z is the unitary matrix of Schur vectors.
!&gt;
!&gt;    Optionally Z may be postmultiplied into an input unitary
!&gt;    matrix Q so that this routine can give the Schur factorization
!&gt;    of a matrix A which has been reduced to the Hessenberg form H
!&gt;    by the unitary matrix Q:  A = Q*H*Q**H = (QZ)*H*(QZ)**H.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          = .TRUE. : the full Schur form T is required;
!&gt;          = .FALSE.: only eigenvalues are required.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          = .TRUE. : the matrix of Schur vectors Z is required;
!&gt;          = .FALSE.: Schur vectors are not required.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;           It is assumed that H is already upper triangular in rows
!&gt;           and columns 1:ILO-1 and IHI+1:N and, if ILO &gt; 1,
!&gt;           H(ILO,ILO-1) is zero. ILO and IHI are normally set by a
!&gt;           previous call to CGEBAL, and then passed to CGEHRD when the
!&gt;           matrix output by CGEBAL is reduced to Hessenberg form.
!&gt;           Otherwise, ILO and IHI should be set to 1 and N,
!&gt;           respectively.  If N &gt; 0, then 1 &lt;= ILO &lt;= IHI &lt;= N.
!&gt;           If N = 0, then ILO = 1 and IHI = 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;           On entry, the upper Hessenberg matrix H.
!&gt;           On exit, if INFO = 0 and WANTT is .TRUE., then H
!&gt;           contains the upper triangular matrix T from the Schur
!&gt;           decomposition (the Schur form). If INFO = 0 and WANT is
!&gt;           .FALSE., then the contents of H are unspecified on exit.
!&gt;           (The output value of H when INFO &gt; 0 is given under the
!&gt;           description of INFO below.)
!&gt;
!&gt;           This subroutine may explicitly set H(i,j) = 0 for i &gt; j and
!&gt;           j = 1, 2, ... ILO-1 or j = IHI+1, IHI+2, ... N.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;           The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;           The computed eigenvalues of H(ILO:IHI,ILO:IHI) are stored
!&gt;           in W(ILO:IHI). If WANTT is .TRUE., then the eigenvalues are
!&gt;           stored in the same order as on the diagonal of the Schur
!&gt;           form returned in H, with W(i) = H(i,i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;           Specify the rows of Z to which transformations must be
!&gt;           applied if WANTZ is .TRUE..
!&gt;           1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,IHI)
!&gt;           If WANTZ is .FALSE., then Z is not referenced.
!&gt;           If WANTZ is .TRUE., then Z(ILO:IHI,ILOZ:IHIZ) is
!&gt;           replaced by Z(ILO:IHI,ILOZ:IHIZ)*U where U is the
!&gt;           orthogonal Schur factor of H(ILO:IHI,ILO:IHI).
!&gt;           (The output value of Z when INFO &gt; 0 is given under
!&gt;           the description of INFO below.)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;           The leading dimension of the array Z.  if WANTZ is .TRUE.
!&gt;           then LDZ &gt;= MAX(1,IHIZ).  Otherwise, LDZ &gt;= 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension LWORK
!&gt;           On exit, if LWORK = -1, WORK(1) returns an estimate of
!&gt;           the optimal value for LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK.  LWORK &gt;= max(1,N)
!&gt;           is sufficient, but LWORK typically as large as 6*N may
!&gt;           be required for optimal performance.  A workspace query
!&gt;           to determine the optimal workspace size is recommended.
!&gt;
!&gt;           If LWORK = -1, then CLAQR4 does a workspace query.
!&gt;           In this case, CLAQR4 checks the input parameters and
!&gt;           estimates the optimal workspace size for the given
!&gt;           values of N, ILO and IHI.  The estimate is returned
!&gt;           in WORK(1).  No error message related to LWORK is
!&gt;           issued by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;             = 0:  successful exit
!&gt;             &gt; 0:  if INFO = i, CLAQR4 failed to compute all of
!&gt;                the eigenvalues.  Elements 1:ilo-1 and i+1:n of WR
!&gt;                and WI contain those eigenvalues which have been
!&gt;                successfully computed.  (Failures are rare.)
!&gt;
!&gt;                If INFO &gt; 0 and WANT is .FALSE., then on exit,
!&gt;                the remaining unconverged eigenvalues are the eigen-
!&gt;                values of the upper Hessenberg matrix rows and
!&gt;                columns ILO through INFO of the final, output
!&gt;                value of H.
!&gt;
!&gt;                If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;
!&gt;           (*)  (initial value of H)*U  = U*(final value of H)
!&gt;
!&gt;                where U is a unitary matrix.  The final
!&gt;                value of  H is upper Hessenberg and triangular in
!&gt;                rows and columns INFO+1 through IHI.
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;
!&gt;                  (final value of Z(ILO:IHI,ILOZ:IHIZ)
!&gt;                   =  (initial value of Z(ILO:IHI,ILOZ:IHIZ)*U
!&gt;
!&gt;                where U is the unitary matrix in (*) (regard-
!&gt;                less of the value of WANTT.)
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .FALSE., then Z is not
!&gt;                accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p><b>References:</b></p> 

<pre> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR
 Algorithm Part I: Maintaining Well Focused Shifts, and Level 3
 Performance, SIAM Journal of Matrix Analysis, volume 23, pages
 929--947, 2002.
</pre>
<p> <br/> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part II: Aggressive Early Deflation, SIAM Journal of Matrix Analysis, volume 23, pages 948--973, 2002.</p> <h3>subroutine dlaqr4 (logical wantt, logical wantz, integer n, integer ilo, integer ihi, double precision, dimension( ldh, * ) h, integer ldh, double precision, dimension( * ) wr, double precision, dimension( * ) wi, integer iloz, integer ihiz, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DLAQR4</b> computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLAQR4 implements one level of recursion for DLAQR0.
!&gt;    It is a complete implementation of the small bulge multi-shift
!&gt;    QR algorithm.  It may be called by DLAQR0 and, for large enough
!&gt;    deflation window size, it may be called by DLAQR3.  This
!&gt;    subroutine is identical to DLAQR0 except that it calls DLAQR2
!&gt;    instead of DLAQR3.
!&gt;
!&gt;    DLAQR4 computes the eigenvalues of a Hessenberg matrix H
!&gt;    and, optionally, the matrices T and Z from the Schur decomposition
!&gt;    H = Z T Z**T, where T is an upper quasi-triangular matrix (the
!&gt;    Schur form), and Z is the orthogonal matrix of Schur vectors.
!&gt;
!&gt;    Optionally Z may be postmultiplied into an input orthogonal
!&gt;    matrix Q so that this routine can give the Schur factorization
!&gt;    of a matrix A which has been reduced to the Hessenberg form H
!&gt;    by the orthogonal matrix Q:  A = Q*H*Q**T = (QZ)*T*(QZ)**T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          = .TRUE. : the full Schur form T is required;
!&gt;          = .FALSE.: only eigenvalues are required.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          = .TRUE. : the matrix of Schur vectors Z is required;
!&gt;          = .FALSE.: Schur vectors are not required.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;           It is assumed that H is already upper triangular in rows
!&gt;           and columns 1:ILO-1 and IHI+1:N and, if ILO &gt; 1,
!&gt;           H(ILO,ILO-1) is zero. ILO and IHI are normally set by a
!&gt;           previous call to DGEBAL, and then passed to DGEHRD when the
!&gt;           matrix output by DGEBAL is reduced to Hessenberg form.
!&gt;           Otherwise, ILO and IHI should be set to 1 and N,
!&gt;           respectively.  If N &gt; 0, then 1 &lt;= ILO &lt;= IHI &lt;= N.
!&gt;           If N = 0, then ILO = 1 and IHI = 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;           On entry, the upper Hessenberg matrix H.
!&gt;           On exit, if INFO = 0 and WANTT is .TRUE., then H contains
!&gt;           the upper quasi-triangular matrix T from the Schur
!&gt;           decomposition (the Schur form); 2-by-2 diagonal blocks
!&gt;           (corresponding to complex conjugate pairs of eigenvalues)
!&gt;           are returned in standard form, with H(i,i) = H(i+1,i+1)
!&gt;           and H(i+1,i)*H(i,i+1) &lt; 0. If INFO = 0 and WANTT is
!&gt;           .FALSE., then the contents of H are unspecified on exit.
!&gt;           (The output value of H when INFO &gt; 0 is given under the
!&gt;           description of INFO below.)
!&gt;
!&gt;           This subroutine may explicitly set H(i,j) = 0 for i &gt; j and
!&gt;           j = 1, 2, ... ILO-1 or j = IHI+1, IHI+2, ... N.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;           The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (IHI)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (IHI)
!&gt;           The real and imaginary parts, respectively, of the computed
!&gt;           eigenvalues of H(ILO:IHI,ILO:IHI) are stored in WR(ILO:IHI)
!&gt;           and WI(ILO:IHI). If two eigenvalues are computed as a
!&gt;           complex conjugate pair, they are stored in consecutive
!&gt;           elements of WR and WI, say the i-th and (i+1)th, with
!&gt;           WI(i) &gt; 0 and WI(i+1) &lt; 0. If WANTT is .TRUE., then
!&gt;           the eigenvalues are stored in the same order as on the
!&gt;           diagonal of the Schur form returned in H, with
!&gt;           WR(i) = H(i,i) and, if H(i:i+1,i:i+1) is a 2-by-2 diagonal
!&gt;           block, WI(i) = sqrt(-H(i+1,i)*H(i,i+1)) and
!&gt;           WI(i+1) = -WI(i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;           Specify the rows of Z to which transformations must be
!&gt;           applied if WANTZ is .TRUE..
!&gt;           1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,IHI)
!&gt;           If WANTZ is .FALSE., then Z is not referenced.
!&gt;           If WANTZ is .TRUE., then Z(ILO:IHI,ILOZ:IHIZ) is
!&gt;           replaced by Z(ILO:IHI,ILOZ:IHIZ)*U where U is the
!&gt;           orthogonal Schur factor of H(ILO:IHI,ILO:IHI).
!&gt;           (The output value of Z when INFO &gt; 0 is given under
!&gt;           the description of INFO below.)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;           The leading dimension of the array Z.  if WANTZ is .TRUE.
!&gt;           then LDZ &gt;= MAX(1,IHIZ).  Otherwise, LDZ &gt;= 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension LWORK
!&gt;           On exit, if LWORK = -1, WORK(1) returns an estimate of
!&gt;           the optimal value for LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK.  LWORK &gt;= max(1,N)
!&gt;           is sufficient, but LWORK typically as large as 6*N may
!&gt;           be required for optimal performance.  A workspace query
!&gt;           to determine the optimal workspace size is recommended.
!&gt;
!&gt;           If LWORK = -1, then DLAQR4 does a workspace query.
!&gt;           In this case, DLAQR4 checks the input parameters and
!&gt;           estimates the optimal workspace size for the given
!&gt;           values of N, ILO and IHI.  The estimate is returned
!&gt;           in WORK(1).  No error message related to LWORK is
!&gt;           issued by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;             = 0:  successful exit
!&gt;             &gt; 0:  if INFO = i, DLAQR4 failed to compute all of
!&gt;                the eigenvalues.  Elements 1:ilo-1 and i+1:n of WR
!&gt;                and WI contain those eigenvalues which have been
!&gt;                successfully computed.  (Failures are rare.)
!&gt;
!&gt;                If INFO &gt; 0 and WANT is .FALSE., then on exit,
!&gt;                the remaining unconverged eigenvalues are the eigen-
!&gt;                values of the upper Hessenberg matrix rows and
!&gt;                columns ILO through INFO of the final, output
!&gt;                value of H.
!&gt;
!&gt;                If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;
!&gt;           (*)  (initial value of H)*U  = U*(final value of H)
!&gt;
!&gt;                where U is a orthogonal matrix.  The final
!&gt;                value of  H is upper Hessenberg and triangular in
!&gt;                rows and columns INFO+1 through IHI.
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;
!&gt;                  (final value of Z(ILO:IHI,ILOZ:IHIZ)
!&gt;                   =  (initial value of Z(ILO:IHI,ILOZ:IHIZ)*U
!&gt;
!&gt;                where U is the orthogonal matrix in (*) (regard-
!&gt;                less of the value of WANTT.)
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .FALSE., then Z is not
!&gt;                accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p><b>References:</b></p> 

<pre> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR
 Algorithm Part I: Maintaining Well Focused Shifts, and Level 3
 Performance, SIAM Journal of Matrix Analysis, volume 23, pages
 929--947, 2002.
</pre>
<p> <br/> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part II: Aggressive Early Deflation, SIAM Journal of Matrix Analysis, volume 23, pages 948--973, 2002.</p> <h3>subroutine slaqr4 (logical wantt, logical wantz, integer n, integer ilo, integer ihi, real, dimension( ldh, * ) h, integer ldh, real, dimension( * ) wr, real, dimension( * ) wi, integer iloz, integer ihiz, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SLAQR4</b> computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLAQR4 implements one level of recursion for SLAQR0.
!&gt;    It is a complete implementation of the small bulge multi-shift
!&gt;    QR algorithm.  It may be called by SLAQR0 and, for large enough
!&gt;    deflation window size, it may be called by SLAQR3.  This
!&gt;    subroutine is identical to SLAQR0 except that it calls SLAQR2
!&gt;    instead of SLAQR3.
!&gt;
!&gt;    SLAQR4 computes the eigenvalues of a Hessenberg matrix H
!&gt;    and, optionally, the matrices T and Z from the Schur decomposition
!&gt;    H = Z T Z**T, where T is an upper quasi-triangular matrix (the
!&gt;    Schur form), and Z is the orthogonal matrix of Schur vectors.
!&gt;
!&gt;    Optionally Z may be postmultiplied into an input orthogonal
!&gt;    matrix Q so that this routine can give the Schur factorization
!&gt;    of a matrix A which has been reduced to the Hessenberg form H
!&gt;    by the orthogonal matrix Q:  A = Q*H*Q**T = (QZ)*T*(QZ)**T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          = .TRUE. : the full Schur form T is required;
!&gt;          = .FALSE.: only eigenvalues are required.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          = .TRUE. : the matrix of Schur vectors Z is required;
!&gt;          = .FALSE.: Schur vectors are not required.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;           It is assumed that H is already upper triangular in rows
!&gt;           and columns 1:ILO-1 and IHI+1:N and, if ILO &gt; 1,
!&gt;           H(ILO,ILO-1) is zero. ILO and IHI are normally set by a
!&gt;           previous call to SGEBAL, and then passed to SGEHRD when the
!&gt;           matrix output by SGEBAL is reduced to Hessenberg form.
!&gt;           Otherwise, ILO and IHI should be set to 1 and N,
!&gt;           respectively.  If N &gt; 0, then 1 &lt;= ILO &lt;= IHI &lt;= N.
!&gt;           If N = 0, then ILO = 1 and IHI = 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;           On entry, the upper Hessenberg matrix H.
!&gt;           On exit, if INFO = 0 and WANTT is .TRUE., then H contains
!&gt;           the upper quasi-triangular matrix T from the Schur
!&gt;           decomposition (the Schur form); 2-by-2 diagonal blocks
!&gt;           (corresponding to complex conjugate pairs of eigenvalues)
!&gt;           are returned in standard form, with H(i,i) = H(i+1,i+1)
!&gt;           and H(i+1,i)*H(i,i+1) &lt; 0. If INFO = 0 and WANTT is
!&gt;           .FALSE., then the contents of H are unspecified on exit.
!&gt;           (The output value of H when INFO &gt; 0 is given under the
!&gt;           description of INFO below.)
!&gt;
!&gt;           This subroutine may explicitly set H(i,j) = 0 for i &gt; j and
!&gt;           j = 1, 2, ... ILO-1 or j = IHI+1, IHI+2, ... N.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;           The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (IHI)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (IHI)
!&gt;           The real and imaginary parts, respectively, of the computed
!&gt;           eigenvalues of H(ILO:IHI,ILO:IHI) are stored in WR(ILO:IHI)
!&gt;           and WI(ILO:IHI). If two eigenvalues are computed as a
!&gt;           complex conjugate pair, they are stored in consecutive
!&gt;           elements of WR and WI, say the i-th and (i+1)th, with
!&gt;           WI(i) &gt; 0 and WI(i+1) &lt; 0. If WANTT is .TRUE., then
!&gt;           the eigenvalues are stored in the same order as on the
!&gt;           diagonal of the Schur form returned in H, with
!&gt;           WR(i) = H(i,i) and, if H(i:i+1,i:i+1) is a 2-by-2 diagonal
!&gt;           block, WI(i) = sqrt(-H(i+1,i)*H(i,i+1)) and
!&gt;           WI(i+1) = -WI(i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;           Specify the rows of Z to which transformations must be
!&gt;           applied if WANTZ is .TRUE..
!&gt;           1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,IHI)
!&gt;           If WANTZ is .FALSE., then Z is not referenced.
!&gt;           If WANTZ is .TRUE., then Z(ILO:IHI,ILOZ:IHIZ) is
!&gt;           replaced by Z(ILO:IHI,ILOZ:IHIZ)*U where U is the
!&gt;           orthogonal Schur factor of H(ILO:IHI,ILO:IHI).
!&gt;           (The output value of Z when INFO &gt; 0 is given under
!&gt;           the description of INFO below.)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;           The leading dimension of the array Z.  if WANTZ is .TRUE.
!&gt;           then LDZ &gt;= MAX(1,IHIZ).  Otherwise, LDZ &gt;= 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension LWORK
!&gt;           On exit, if LWORK = -1, WORK(1) returns an estimate of
!&gt;           the optimal value for LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK.  LWORK &gt;= max(1,N)
!&gt;           is sufficient, but LWORK typically as large as 6*N may
!&gt;           be required for optimal performance.  A workspace query
!&gt;           to determine the optimal workspace size is recommended.
!&gt;
!&gt;           If LWORK = -1, then SLAQR4 does a workspace query.
!&gt;           In this case, SLAQR4 checks the input parameters and
!&gt;           estimates the optimal workspace size for the given
!&gt;           values of N, ILO and IHI.  The estimate is returned
!&gt;           in WORK(1).  No error message related to LWORK is
!&gt;           issued by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt; \verbatim
!&gt;          INFO is INTEGER
!&gt;             = 0:  successful exit
!&gt;             &gt; 0:  if INFO = i, SLAQR4 failed to compute all of
!&gt;                the eigenvalues.  Elements 1:ilo-1 and i+1:n of WR
!&gt;                and WI contain those eigenvalues which have been
!&gt;                successfully computed.  (Failures are rare.)
!&gt;
!&gt;                If INFO &gt; 0 and WANT is .FALSE., then on exit,
!&gt;                the remaining unconverged eigenvalues are the eigen-
!&gt;                values of the upper Hessenberg matrix rows and
!&gt;                columns ILO through INFO of the final, output
!&gt;                value of H.
!&gt;
!&gt;                If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;
!&gt;           (*)  (initial value of H)*U  = U*(final value of H)
!&gt;
!&gt;                where U is a orthogonal matrix.  The final
!&gt;                value of  H is upper Hessenberg and triangular in
!&gt;                rows and columns INFO+1 through IHI.
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;
!&gt;                  (final value of Z(ILO:IHI,ILOZ:IHIZ)
!&gt;                   =  (initial value of Z(ILO:IHI,ILOZ:IHIZ)*U
!&gt;
!&gt;                where U is the orthogonal matrix in (*) (regard-
!&gt;                less of the value of WANTT.)
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .FALSE., then Z is not
!&gt;                accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p><b>References:</b></p> 

<pre> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR
 Algorithm Part I: Maintaining Well Focused Shifts, and Level 3
 Performance, SIAM Journal of Matrix Analysis, volume 23, pages
 929--947, 2002.
</pre>
<p> <br/> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part II: Aggressive Early Deflation, SIAM Journal of Matrix Analysis, volume 23, pages 948--973, 2002.</p> <h3>subroutine zlaqr4 (logical wantt, logical wantz, integer n, integer ilo, integer ihi, complex*16, dimension( ldh, * ) h, integer ldh, complex*16, dimension( * ) w, integer iloz, integer ihiz, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZLAQR4</b> computes the eigenvalues of a Hessenberg matrix, and optionally the matrices from the Schur decomposition.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLAQR4 implements one level of recursion for ZLAQR0.
!&gt;    It is a complete implementation of the small bulge multi-shift
!&gt;    QR algorithm.  It may be called by ZLAQR0 and, for large enough
!&gt;    deflation window size, it may be called by ZLAQR3.  This
!&gt;    subroutine is identical to ZLAQR0 except that it calls ZLAQR2
!&gt;    instead of ZLAQR3.
!&gt;
!&gt;    ZLAQR4 computes the eigenvalues of a Hessenberg matrix H
!&gt;    and, optionally, the matrices T and Z from the Schur decomposition
!&gt;    H = Z T Z**H, where T is an upper triangular matrix (the
!&gt;    Schur form), and Z is the unitary matrix of Schur vectors.
!&gt;
!&gt;    Optionally Z may be postmultiplied into an input unitary
!&gt;    matrix Q so that this routine can give the Schur factorization
!&gt;    of a matrix A which has been reduced to the Hessenberg form H
!&gt;    by the unitary matrix Q:  A = Q*H*Q**H = (QZ)*H*(QZ)**H.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>WANTT</i></p>
<pre>!&gt;          WANTT is LOGICAL
!&gt;          = .TRUE. : the full Schur form T is required;
!&gt;          = .FALSE.: only eigenvalues are required.
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL
!&gt;          = .TRUE. : the matrix of Schur vectors Z is required;
!&gt;          = .FALSE.: Schur vectors are not required.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;           It is assumed that H is already upper triangular in rows
!&gt;           and columns 1:ILO-1 and IHI+1:N and, if ILO &gt; 1,
!&gt;           H(ILO,ILO-1) is zero. ILO and IHI are normally set by a
!&gt;           previous call to ZGEBAL, and then passed to ZGEHRD when the
!&gt;           matrix output by ZGEBAL is reduced to Hessenberg form.
!&gt;           Otherwise, ILO and IHI should be set to 1 and N,
!&gt;           respectively.  If N &gt; 0, then 1 &lt;= ILO &lt;= IHI &lt;= N.
!&gt;           If N = 0, then ILO = 1 and IHI = 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;           On entry, the upper Hessenberg matrix H.
!&gt;           On exit, if INFO = 0 and WANTT is .TRUE., then H
!&gt;           contains the upper triangular matrix T from the Schur
!&gt;           decomposition (the Schur form). If INFO = 0 and WANT is
!&gt;           .FALSE., then the contents of H are unspecified on exit.
!&gt;           (The output value of H when INFO &gt; 0 is given under the
!&gt;           description of INFO below.)
!&gt;
!&gt;           This subroutine may explicitly set H(i,j) = 0 for i &gt; j and
!&gt;           j = 1, 2, ... ILO-1 or j = IHI+1, IHI+2, ... N.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;           The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;           The computed eigenvalues of H(ILO:IHI,ILO:IHI) are stored
!&gt;           in W(ILO:IHI). If WANTT is .TRUE., then the eigenvalues are
!&gt;           stored in the same order as on the diagonal of the Schur
!&gt;           form returned in H, with W(i) = H(i,i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;           Specify the rows of Z to which transformations must be
!&gt;           applied if WANTZ is .TRUE..
!&gt;           1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,IHI)
!&gt;           If WANTZ is .FALSE., then Z is not referenced.
!&gt;           If WANTZ is .TRUE., then Z(ILO:IHI,ILOZ:IHIZ) is
!&gt;           replaced by Z(ILO:IHI,ILOZ:IHIZ)*U where U is the
!&gt;           orthogonal Schur factor of H(ILO:IHI,ILO:IHI).
!&gt;           (The output value of Z when INFO &gt; 0 is given under
!&gt;           the description of INFO below.)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;           The leading dimension of the array Z.  if WANTZ is .TRUE.
!&gt;           then LDZ &gt;= MAX(1,IHIZ).  Otherwise, LDZ &gt;= 1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension LWORK
!&gt;           On exit, if LWORK = -1, WORK(1) returns an estimate of
!&gt;           the optimal value for LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK.  LWORK &gt;= max(1,N)
!&gt;           is sufficient, but LWORK typically as large as 6*N may
!&gt;           be required for optimal performance.  A workspace query
!&gt;           to determine the optimal workspace size is recommended.
!&gt;
!&gt;           If LWORK = -1, then ZLAQR4 does a workspace query.
!&gt;           In this case, ZLAQR4 checks the input parameters and
!&gt;           estimates the optimal workspace size for the given
!&gt;           values of N, ILO and IHI.  The estimate is returned
!&gt;           in WORK(1).  No error message related to LWORK is
!&gt;           issued by XERBLA.  Neither H nor Z are accessed.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;             =  0:  successful exit
!&gt;             &gt; 0:  if INFO = i, ZLAQR4 failed to compute all of
!&gt;                the eigenvalues.  Elements 1:ilo-1 and i+1:n of WR
!&gt;                and WI contain those eigenvalues which have been
!&gt;                successfully computed.  (Failures are rare.)
!&gt;
!&gt;                If INFO &gt; 0 and WANT is .FALSE., then on exit,
!&gt;                the remaining unconverged eigenvalues are the eigen-
!&gt;                values of the upper Hessenberg matrix rows and
!&gt;                columns ILO through INFO of the final, output
!&gt;                value of H.
!&gt;
!&gt;                If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;
!&gt;           (*)  (initial value of H)*U  = U*(final value of H)
!&gt;
!&gt;                where U is a unitary matrix.  The final
!&gt;                value of  H is upper Hessenberg and triangular in
!&gt;                rows and columns INFO+1 through IHI.
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;
!&gt;                  (final value of Z(ILO:IHI,ILOZ:IHIZ)
!&gt;                   =  (initial value of Z(ILO:IHI,ILOZ:IHIZ)*U
!&gt;
!&gt;                where U is the unitary matrix in (*) (regard-
!&gt;                less of the value of WANTT.)
!&gt;
!&gt;                If INFO &gt; 0 and WANTZ is .FALSE., then Z is not
!&gt;                accessed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p>
<p><b>References:</b></p> 

<pre> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR
 Algorithm Part I: Maintaining Well Focused Shifts, and Level 3
 Performance, SIAM Journal of Matrix Analysis, volume 23, pages
 929--947, 2002.
</pre>
<p> <br/> K. Braman, R. Byers and R. Mathias, The Multi-Shift QR Algorithm Part II: Aggressive Early Deflation, SIAM Journal of Matrix Analysis, volume 23, pages 948--973, 2002.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
