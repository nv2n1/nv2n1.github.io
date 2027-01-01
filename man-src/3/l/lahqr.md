---
title: "lahqr(3)"
name: "lahqr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lahqr/"
description: "lahqr – lahqr: eig of Hessenberg, step in hseqr"
---

<p>lahqr – lahqr: eig of Hessenberg, step in hseqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clahqr (wantt, wantz, n, ilo, ihi, h, ldh, w, iloz, ihiz, z, ldz, info) CLAHQR computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm. subroutine dlahqr (wantt, wantz, n, ilo, ihi, h, ldh, wr, wi, iloz, ihiz, z, ldz, info) DLAHQR computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm. subroutine slahqr (wantt, wantz, n, ilo, ihi, h, ldh, wr, wi, iloz, ihiz, z, ldz, info) SLAHQR computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm. subroutine zlahqr (wantt, wantz, n, ilo, ihi, h, ldh, w, iloz, ihiz, z, ldz, info) ZLAHQR computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm.</p> <h2>Function Documentation</h2> <h3>subroutine clahqr (logical wantt, logical wantz, integer n, integer ilo, integer ihi, complex, dimension( ldh, * ) h, integer ldh, complex, dimension( * ) w, integer iloz, integer ihiz, complex, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>CLAHQR</b> computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLAHQR is an auxiliary routine called by CHSEQR to update the
!&gt;    eigenvalues and Schur decomposition already computed by CHSEQR, by
!&gt;    dealing with the Hessenberg submatrix in rows and columns ILO to
!&gt;    IHI.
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
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          It is assumed that H is already upper triangular in rows and
!&gt;          columns IHI+1:N, and that H(ILO,ILO-1) = 0 (unless ILO = 1).
!&gt;          CLAHQR works primarily with the Hessenberg submatrix in rows
!&gt;          and columns ILO to IHI, but applies transformations to all of
!&gt;          H if WANTT is .TRUE..
!&gt;          1 &lt;= ILO &lt;= max(1,IHI); IHI &lt;= N.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;          On entry, the upper Hessenberg matrix H.
!&gt;          On exit, if INFO is zero and if WANTT is .TRUE., then H
!&gt;          is upper triangular in rows and columns ILO:IHI.  If INFO
!&gt;          is zero and if WANTT is .FALSE., then the contents of H
!&gt;          are unspecified on exit.  The output state of H in case
!&gt;          INF is positive is below under the description of INFO.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;          The computed eigenvalues ILO to IHI are stored in the
!&gt;          corresponding elements of W. If WANTT is .TRUE., the
!&gt;          eigenvalues are stored in the same order as on the diagonal
!&gt;          of the Schur form returned in H, with W(i) = H(i,i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE..
!&gt;          1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,N)
!&gt;          If WANTZ is .TRUE., on entry Z must contain the current
!&gt;          matrix Z of transformations accumulated by CHSEQR, and on
!&gt;          exit Z has been updated; transformations are applied only to
!&gt;          the submatrix Z(ILOZ:IHIZ,ILO:IHI).
!&gt;          If WANTZ is .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &gt; 0:  if INFO = i, CLAHQR failed to compute all the
!&gt;                  eigenvalues ILO to IHI in a total of 30 iterations
!&gt;                  per eigenvalue; elements i+1:ihi of W contain
!&gt;                  those eigenvalues which have been successfully
!&gt;                  computed.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .FALSE., then on exit,
!&gt;                  the remaining unconverged eigenvalues are the
!&gt;                  eigenvalues of the upper Hessenberg matrix
!&gt;                  rows and columns ILO through INFO of the final,
!&gt;                  output value of H.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;          (*)       (initial value of H)*U  = U*(final value of H)
!&gt;                  where U is an orthogonal matrix.    The final
!&gt;                  value of H is upper Hessenberg and triangular in
!&gt;                  rows and columns INFO+1 through IHI.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;                      (final value of Z)  = (initial value of Z)*U
!&gt;                  where U is the orthogonal matrix in (*)
!&gt;                  (regardless of the value of WANTT.)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;     02-96 Based on modifications by
!&gt;     David Day, Sandia National Laboratory, USA
!&gt;
!&gt;     12-04 Further modifications by
!&gt;     Ralph Byers, University of Kansas, USA
!&gt;     This is a modified version of CLAHQR from LAPACK version 3.0.
!&gt;     It is (1) more robust against overflow and underflow and
!&gt;     (2) adopts the more conservative Ahues &amp; Tisseur stopping
!&gt;     criterion (LAWN 122, 1997).
!&gt; </pre> <h3>subroutine dlahqr (logical wantt, logical wantz, integer n, integer ilo, integer ihi, double precision, dimension( ldh, * ) h, integer ldh, double precision, dimension( * ) wr, double precision, dimension( * ) wi, integer iloz, integer ihiz, double precision, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>DLAHQR</b> computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLAHQR is an auxiliary routine called by DHSEQR to update the
!&gt;    eigenvalues and Schur decomposition already computed by DHSEQR, by
!&gt;    dealing with the Hessenberg submatrix in rows and columns ILO to
!&gt;    IHI.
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
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          It is assumed that H is already upper quasi-triangular in
!&gt;          rows and columns IHI+1:N, and that H(ILO,ILO-1) = 0 (unless
!&gt;          ILO = 1). DLAHQR works primarily with the Hessenberg
!&gt;          submatrix in rows and columns ILO to IHI, but applies
!&gt;          transformations to all of H if WANTT is .TRUE..
!&gt;          1 &lt;= ILO &lt;= max(1,IHI); IHI &lt;= N.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;          On entry, the upper Hessenberg matrix H.
!&gt;          On exit, if INFO is zero and if WANTT is .TRUE., H is upper
!&gt;          quasi-triangular in rows and columns ILO:IHI, with any
!&gt;          2-by-2 diagonal blocks in standard form. If INFO is zero
!&gt;          and WANTT is .FALSE., the contents of H are unspecified on
!&gt;          exit.  The output state of H if INFO is nonzero is given
!&gt;          below under the description of INFO.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (N)
!&gt;          The real and imaginary parts, respectively, of the computed
!&gt;          eigenvalues ILO to IHI are stored in the corresponding
!&gt;          elements of WR and WI. If two eigenvalues are computed as a
!&gt;          complex conjugate pair, they are stored in consecutive
!&gt;          elements of WR and WI, say the i-th and (i+1)th, with
!&gt;          WI(i) &gt; 0 and WI(i+1) &lt; 0. If WANTT is .TRUE., the
!&gt;          eigenvalues are stored in the same order as on the diagonal
!&gt;          of the Schur form returned in H, with WR(i) = H(i,i), and, if
!&gt;          H(i:i+1,i:i+1) is a 2-by-2 diagonal block,
!&gt;          WI(i) = sqrt(H(i+1,i)*H(i,i+1)) and WI(i+1) = -WI(i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE..
!&gt;          1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,N)
!&gt;          If WANTZ is .TRUE., on entry Z must contain the current
!&gt;          matrix Z of transformations accumulated by DHSEQR, and on
!&gt;          exit Z has been updated; transformations are applied only to
!&gt;          the submatrix Z(ILOZ:IHIZ,ILO:IHI).
!&gt;          If WANTZ is .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit
!&gt;           &gt; 0:  If INFO = i, DLAHQR failed to compute all the
!&gt;                  eigenvalues ILO to IHI in a total of 30 iterations
!&gt;                  per eigenvalue; elements i+1:ihi of WR and WI
!&gt;                  contain those eigenvalues which have been
!&gt;                  successfully computed.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .FALSE., then on exit,
!&gt;                  the remaining unconverged eigenvalues are the
!&gt;                  eigenvalues of the upper Hessenberg matrix rows
!&gt;                  and columns ILO through INFO of the final, output
!&gt;                  value of H.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;          (*)       (initial value of H)*U  = U*(final value of H)
!&gt;                  where U is an orthogonal matrix.    The final
!&gt;                  value of H is upper Hessenberg and triangular in
!&gt;                  rows and columns INFO+1 through IHI.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;                      (final value of Z)  = (initial value of Z)*U
!&gt;                  where U is the orthogonal matrix in (*)
!&gt;                  (regardless of the value of WANTT.)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     02-96 Based on modifications by
!&gt;     David Day, Sandia National Laboratory, USA
!&gt;
!&gt;     12-04 Further modifications by
!&gt;     Ralph Byers, University of Kansas, USA
!&gt;     This is a modified version of DLAHQR from LAPACK version 3.0.
!&gt;     It is (1) more robust against overflow and underflow and
!&gt;     (2) adopts the more conservative Ahues &amp; Tisseur stopping
!&gt;     criterion (LAWN 122, 1997).
!&gt; </pre> <h3>subroutine slahqr (logical wantt, logical wantz, integer n, integer ilo, integer ihi, real, dimension( ldh, * ) h, integer ldh, real, dimension( * ) wr, real, dimension( * ) wi, integer iloz, integer ihiz, real, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>SLAHQR</b> computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLAHQR is an auxiliary routine called by SHSEQR to update the
!&gt;    eigenvalues and Schur decomposition already computed by SHSEQR, by
!&gt;    dealing with the Hessenberg submatrix in rows and columns ILO to
!&gt;    IHI.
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
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          It is assumed that H is already upper quasi-triangular in
!&gt;          rows and columns IHI+1:N, and that H(ILO,ILO-1) = 0 (unless
!&gt;          ILO = 1). SLAHQR works primarily with the Hessenberg
!&gt;          submatrix in rows and columns ILO to IHI, but applies
!&gt;          transformations to all of H if WANTT is .TRUE..
!&gt;          1 &lt;= ILO &lt;= max(1,IHI); IHI &lt;= N.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;          On entry, the upper Hessenberg matrix H.
!&gt;          On exit, if INFO is zero and if WANTT is .TRUE., H is upper
!&gt;          quasi-triangular in rows and columns ILO:IHI, with any
!&gt;          2-by-2 diagonal blocks in standard form. If INFO is zero
!&gt;          and WANTT is .FALSE., the contents of H are unspecified on
!&gt;          exit.  The output state of H if INFO is nonzero is given
!&gt;          below under the description of INFO.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (N)
!&gt;          The real and imaginary parts, respectively, of the computed
!&gt;          eigenvalues ILO to IHI are stored in the corresponding
!&gt;          elements of WR and WI. If two eigenvalues are computed as a
!&gt;          complex conjugate pair, they are stored in consecutive
!&gt;          elements of WR and WI, say the i-th and (i+1)th, with
!&gt;          WI(i) &gt; 0 and WI(i+1) &lt; 0. If WANTT is .TRUE., the
!&gt;          eigenvalues are stored in the same order as on the diagonal
!&gt;          of the Schur form returned in H, with WR(i) = H(i,i), and, if
!&gt;          H(i:i+1,i:i+1) is a 2-by-2 diagonal block,
!&gt;          WI(i) = sqrt(H(i+1,i)*H(i,i+1)) and WI(i+1) = -WI(i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE..
!&gt;          1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,N)
!&gt;          If WANTZ is .TRUE., on entry Z must contain the current
!&gt;          matrix Z of transformations accumulated by SHSEQR, and on
!&gt;          exit Z has been updated; transformations are applied only to
!&gt;          the submatrix Z(ILOZ:IHIZ,ILO:IHI).
!&gt;          If WANTZ is .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:   successful exit
!&gt;           &gt; 0:   If INFO = i, SLAHQR failed to compute all the
!&gt;                  eigenvalues ILO to IHI in a total of 30 iterations
!&gt;                  per eigenvalue; elements i+1:ihi of WR and WI
!&gt;                  contain those eigenvalues which have been
!&gt;                  successfully computed.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .FALSE., then on exit,
!&gt;                  the remaining unconverged eigenvalues are the
!&gt;                  eigenvalues of the upper Hessenberg matrix rows
!&gt;                  and columns ILO through INFO of the final, output
!&gt;                  value of H.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;          (*)       (initial value of H)*U  = U*(final value of H)
!&gt;                  where U is an orthogonal matrix.    The final
!&gt;                  value of H is upper Hessenberg and triangular in
!&gt;                  rows and columns INFO+1 through IHI.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;                      (final value of Z)  = (initial value of Z)*U
!&gt;                  where U is the orthogonal matrix in (*)
!&gt;                  (regardless of the value of WANTT.)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;     02-96 Based on modifications by
!&gt;     David Day, Sandia National Laboratory, USA
!&gt;
!&gt;     12-04 Further modifications by
!&gt;     Ralph Byers, University of Kansas, USA
!&gt;     This is a modified version of SLAHQR from LAPACK version 3.0.
!&gt;     It is (1) more robust against overflow and underflow and
!&gt;     (2) adopts the more conservative Ahues &amp; Tisseur stopping
!&gt;     criterion (LAWN 122, 1997).
!&gt; </pre> <h3>subroutine zlahqr (logical wantt, logical wantz, integer n, integer ilo, integer ihi, complex*16, dimension( ldh, * ) h, integer ldh, complex*16, dimension( * ) w, integer iloz, integer ihiz, complex*16, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>ZLAHQR</b> computes the eigenvalues and Schur factorization of an upper Hessenberg matrix, using the double-shift/single-shift QR algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLAHQR is an auxiliary routine called by CHSEQR to update the
!&gt;    eigenvalues and Schur decomposition already computed by CHSEQR, by
!&gt;    dealing with the Hessenberg submatrix in rows and columns ILO to
!&gt;    IHI.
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
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          It is assumed that H is already upper triangular in rows and
!&gt;          columns IHI+1:N, and that H(ILO,ILO-1) = 0 (unless ILO = 1).
!&gt;          ZLAHQR works primarily with the Hessenberg submatrix in rows
!&gt;          and columns ILO to IHI, but applies transformations to all of
!&gt;          H if WANTT is .TRUE..
!&gt;          1 &lt;= ILO &lt;= max(1,IHI); IHI &lt;= N.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;          On entry, the upper Hessenberg matrix H.
!&gt;          On exit, if INFO is zero and if WANTT is .TRUE., then H
!&gt;          is upper triangular in rows and columns ILO:IHI.  If INFO
!&gt;          is zero and if WANTT is .FALSE., then the contents of H
!&gt;          are unspecified on exit.  The output state of H in case
!&gt;          INF is positive is below under the description of INFO.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H. LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;          The computed eigenvalues ILO to IHI are stored in the
!&gt;          corresponding elements of W. If WANTT is .TRUE., the
!&gt;          eigenvalues are stored in the same order as on the diagonal
!&gt;          of the Schur form returned in H, with W(i) = H(i,i).
!&gt; </pre>
<p><i>ILOZ</i></p>

<pre>!&gt;          ILOZ is INTEGER
!&gt; </pre>
<p><i>IHIZ</i></p>

<pre>!&gt;          IHIZ is INTEGER
!&gt;          Specify the rows of Z to which transformations must be
!&gt;          applied if WANTZ is .TRUE..
!&gt;          1 &lt;= ILOZ &lt;= ILO; IHI &lt;= IHIZ &lt;= N.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,N)
!&gt;          If WANTZ is .TRUE., on entry Z must contain the current
!&gt;          matrix Z of transformations accumulated by CHSEQR, and on
!&gt;          exit Z has been updated; transformations are applied only to
!&gt;          the submatrix Z(ILOZ:IHIZ,ILO:IHI).
!&gt;          If WANTZ is .FALSE., Z is not referenced.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z. LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:   successful exit
!&gt;           &gt; 0:   if INFO = i, ZLAHQR failed to compute all the
!&gt;                  eigenvalues ILO to IHI in a total of 30 iterations
!&gt;                  per eigenvalue; elements i+1:ihi of W contain
!&gt;                  those eigenvalues which have been successfully
!&gt;                  computed.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .FALSE., then on exit,
!&gt;                  the remaining unconverged eigenvalues are the
!&gt;                  eigenvalues of the upper Hessenberg matrix
!&gt;                  rows and columns ILO through INFO of the final,
!&gt;                  output value of H.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTT is .TRUE., then on exit
!&gt;          (*)       (initial value of H)*U  = U*(final value of H)
!&gt;                  where U is an orthogonal matrix.    The final
!&gt;                  value of H is upper Hessenberg and triangular in
!&gt;                  rows and columns INFO+1 through IHI.
!&gt;
!&gt;                  If INFO &gt; 0 and WANTZ is .TRUE., then on exit
!&gt;                      (final value of Z)  = (initial value of Z)*U
!&gt;                  where U is the orthogonal matrix in (*)
!&gt;                  (regardless of the value of WANTT.)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt;     02-96 Based on modifications by
!&gt;     David Day, Sandia National Laboratory, USA
!&gt;
!&gt;     12-04 Further modifications by
!&gt;     Ralph Byers, University of Kansas, USA
!&gt;     This is a modified version of ZLAHQR from LAPACK version 3.0.
!&gt;     It is (1) more robust against overflow and underflow and
!&gt;     (2) adopts the more conservative Ahues &amp; Tisseur stopping
!&gt;     criterion (LAWN 122, 1997).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
