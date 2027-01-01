---
title: "trevc3(3)"
name: "trevc3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trevc3/"
description: "trevc3 – trevc3: eigenvectors of triangular Schur form, blocked"
---

<p>trevc3 – trevc3: eigenvectors of triangular Schur form, blocked</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrevc3 (side, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, mm, m, work, lwork, rwork, lrwork, info) CTREVC3 subroutine dtrevc3 (side, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, mm, m, work, lwork, info) DTREVC3 subroutine strevc3 (side, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, mm, m, work, lwork, info) STREVC3 subroutine ztrevc3 (side, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, mm, m, work, lwork, rwork, lrwork, info) ZTREVC3</p> <h2>Function Documentation</h2> <h3>subroutine ctrevc3 (character side, character howmny, logical, dimension( * ) select, integer n, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b>CTREVC3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTREVC3 computes some or all of the right and/or left eigenvectors of
!&gt; a complex upper triangular matrix T.
!&gt; Matrices of this type are produced by the Schur factorization of
!&gt; a complex general matrix:  A = Q*T*Q**H, as computed by CHSEQR.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of T corresponding
!&gt; to an eigenvalue w are defined by:
!&gt;
!&gt;              T*x = w*x,     (y**H)*T = w*(y**H)
!&gt;
!&gt; where y**H denotes the conjugate transpose of the vector y.
!&gt; The eigenvalues are not input to this routine, but are read directly
!&gt; from the diagonal of T.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of T, or the products Q*X and/or Q*Y, where Q is an
!&gt; input matrix. If Q is the unitary factor that reduces a matrix A to
!&gt; Schur form T, then Q*X and Q*Y are the matrices of right and left
!&gt; eigenvectors of A.
!&gt;
!&gt; This uses a Level 3 BLAS version of the back transformation.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  compute right eigenvectors only;
!&gt;          = 'L':  compute left eigenvectors only;
!&gt;          = 'B':  compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A':  compute all right and/or left eigenvectors;
!&gt;          = 'B':  compute all right and/or left eigenvectors,
!&gt;                  backtransformed using the matrices supplied in
!&gt;                  VR and/or VL;
!&gt;          = 'S':  compute selected right and/or left eigenvectors,
!&gt;                  as indicated by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenvectors to be
!&gt;          computed.
!&gt;          The eigenvector corresponding to the j-th eigenvalue is
!&gt;          computed if SELECT(j) = .TRUE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          The upper triangular matrix T.  T is modified, but restored
!&gt;          on exit.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the unitary matrix Q of
!&gt;          Schur vectors returned by CHSEQR).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VL, in the same order as their
!&gt;                           eigenvalues.
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1, and if SIDE = 'L' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Q (usually the unitary matrix Q of
!&gt;          Schur vectors returned by CHSEQR).
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*X;
!&gt;          if HOWMNY = 'S', the right eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VR, in the same order as their
!&gt;                           eigenvalues.
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1, and if SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.
!&gt;          If HOWMNY = 'A' or 'B', M is set to N.
!&gt;          Each selected eigenvector occupies one column.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of array WORK. LWORK &gt;= max(1,2*N).
!&gt;          For optimum performance, LWORK &gt;= N + 2*N*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (LRWORK)
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of array RWORK. LRWORK &gt;= max(1,N).
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the RWORK array, returns
!&gt;          this value as the first entry of the RWORK array, and no error
!&gt;          message related to LRWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The algorithm used in this program is basically backward (forward)
!&gt;  substitution, with scaling to make the the code robust against
!&gt;  possible overflow.
!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x| + |y|.
!&gt; </pre> <h3>subroutine dtrevc3 (character side, character howmny, logical, dimension( * ) select, integer n, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DTREVC3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTREVC3 computes some or all of the right and/or left eigenvectors of
!&gt; a real upper quasi-triangular matrix T.
!&gt; Matrices of this type are produced by the Schur factorization of
!&gt; a real general matrix:  A = Q*T*Q**T, as computed by DHSEQR.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of T corresponding
!&gt; to an eigenvalue w are defined by:
!&gt;
!&gt;    T*x = w*x,     (y**T)*T = w*(y**T)
!&gt;
!&gt; where y**T denotes the transpose of the vector y.
!&gt; The eigenvalues are not input to this routine, but are read directly
!&gt; from the diagonal blocks of T.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of T, or the products Q*X and/or Q*Y, where Q is an
!&gt; input matrix. If Q is the orthogonal factor that reduces a matrix
!&gt; A to Schur form T, then Q*X and Q*Y are the matrices of right and
!&gt; left eigenvectors of A.
!&gt;
!&gt; This uses a Level 3 BLAS version of the back transformation.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  compute right eigenvectors only;
!&gt;          = 'L':  compute left eigenvectors only;
!&gt;          = 'B':  compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A':  compute all right and/or left eigenvectors;
!&gt;          = 'B':  compute all right and/or left eigenvectors,
!&gt;                  backtransformed by the matrices in VR and/or VL;
!&gt;          = 'S':  compute selected right and/or left eigenvectors,
!&gt;                  as indicated by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenvectors to be
!&gt;          computed.
!&gt;          If w(j) is a real eigenvalue, the corresponding real
!&gt;          eigenvector is computed if SELECT(j) is .TRUE..
!&gt;          If w(j) and w(j+1) are the real and imaginary parts of a
!&gt;          complex eigenvalue, the corresponding complex eigenvector is
!&gt;          computed if either SELECT(j) or SELECT(j+1) is .TRUE., and
!&gt;          on exit SELECT(j) is set to .TRUE. and SELECT(j+1) is set to
!&gt;          .FALSE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          The upper quasi-triangular matrix T in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the orthogonal matrix Q
!&gt;          of Schur vectors returned by DHSEQR).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VL, in the same order as their
!&gt;                           eigenvalues.
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part, and the second the imaginary part.
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1, and if SIDE = 'L' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Q (usually the orthogonal matrix Q
!&gt;          of Schur vectors returned by DHSEQR).
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*X;
!&gt;          if HOWMNY = 'S', the right eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VR, in the same order as their
!&gt;                           eigenvalues.
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part and the second the imaginary part.
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1, and if SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.
!&gt;          If HOWMNY = 'A' or 'B', M is set to N.
!&gt;          Each selected real eigenvector occupies one column and each
!&gt;          selected complex eigenvector occupies two columns.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of array WORK. LWORK &gt;= max(1,3*N).
!&gt;          For optimum performance, LWORK &gt;= N + 2*N*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The algorithm used in this program is basically backward (forward)
!&gt;  substitution, with scaling to make the the code robust against
!&gt;  possible overflow.
!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x| + |y|.
!&gt; </pre> <h3>subroutine strevc3 (character side, character howmny, logical, dimension( * ) select, integer n, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>STREVC3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STREVC3 computes some or all of the right and/or left eigenvectors of
!&gt; a real upper quasi-triangular matrix T.
!&gt; Matrices of this type are produced by the Schur factorization of
!&gt; a real general matrix:  A = Q*T*Q**T, as computed by SHSEQR.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of T corresponding
!&gt; to an eigenvalue w are defined by:
!&gt;
!&gt;    T*x = w*x,     (y**T)*T = w*(y**T)
!&gt;
!&gt; where y**T denotes the transpose of the vector y.
!&gt; The eigenvalues are not input to this routine, but are read directly
!&gt; from the diagonal blocks of T.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of T, or the products Q*X and/or Q*Y, where Q is an
!&gt; input matrix. If Q is the orthogonal factor that reduces a matrix
!&gt; A to Schur form T, then Q*X and Q*Y are the matrices of right and
!&gt; left eigenvectors of A.
!&gt;
!&gt; This uses a Level 3 BLAS version of the back transformation.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  compute right eigenvectors only;
!&gt;          = 'L':  compute left eigenvectors only;
!&gt;          = 'B':  compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A':  compute all right and/or left eigenvectors;
!&gt;          = 'B':  compute all right and/or left eigenvectors,
!&gt;                  backtransformed by the matrices in VR and/or VL;
!&gt;          = 'S':  compute selected right and/or left eigenvectors,
!&gt;                  as indicated by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenvectors to be
!&gt;          computed.
!&gt;          If w(j) is a real eigenvalue, the corresponding real
!&gt;          eigenvector is computed if SELECT(j) is .TRUE..
!&gt;          If w(j) and w(j+1) are the real and imaginary parts of a
!&gt;          complex eigenvalue, the corresponding complex eigenvector is
!&gt;          computed if either SELECT(j) or SELECT(j+1) is .TRUE., and
!&gt;          on exit SELECT(j) is set to .TRUE. and SELECT(j+1) is set to
!&gt;          .FALSE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          The upper quasi-triangular matrix T in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the orthogonal matrix Q
!&gt;          of Schur vectors returned by SHSEQR).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VL, in the same order as their
!&gt;                           eigenvalues.
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part, and the second the imaginary part.
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1, and if SIDE = 'L' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Q (usually the orthogonal matrix Q
!&gt;          of Schur vectors returned by SHSEQR).
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*X;
!&gt;          if HOWMNY = 'S', the right eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VR, in the same order as their
!&gt;                           eigenvalues.
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part and the second the imaginary part.
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1, and if SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.
!&gt;          If HOWMNY = 'A' or 'B', M is set to N.
!&gt;          Each selected real eigenvector occupies one column and each
!&gt;          selected complex eigenvector occupies two columns.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of array WORK. LWORK &gt;= max(1,3*N).
!&gt;          For optimum performance, LWORK &gt;= N + 2*N*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The algorithm used in this program is basically backward (forward)
!&gt;  substitution, with scaling to make the the code robust against
!&gt;  possible overflow.
!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x| + |y|.
!&gt; </pre> <h3>subroutine ztrevc3 (character side, character howmny, logical, dimension( * ) select, integer n, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b>ZTREVC3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTREVC3 computes some or all of the right and/or left eigenvectors of
!&gt; a complex upper triangular matrix T.
!&gt; Matrices of this type are produced by the Schur factorization of
!&gt; a complex general matrix:  A = Q*T*Q**H, as computed by ZHSEQR.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of T corresponding
!&gt; to an eigenvalue w are defined by:
!&gt;
!&gt;              T*x = w*x,     (y**H)*T = w*(y**H)
!&gt;
!&gt; where y**H denotes the conjugate transpose of the vector y.
!&gt; The eigenvalues are not input to this routine, but are read directly
!&gt; from the diagonal of T.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of T, or the products Q*X and/or Q*Y, where Q is an
!&gt; input matrix. If Q is the unitary factor that reduces a matrix A to
!&gt; Schur form T, then Q*X and Q*Y are the matrices of right and left
!&gt; eigenvectors of A.
!&gt;
!&gt; This uses a Level 3 BLAS version of the back transformation.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  compute right eigenvectors only;
!&gt;          = 'L':  compute left eigenvectors only;
!&gt;          = 'B':  compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A':  compute all right and/or left eigenvectors;
!&gt;          = 'B':  compute all right and/or left eigenvectors,
!&gt;                  backtransformed using the matrices supplied in
!&gt;                  VR and/or VL;
!&gt;          = 'S':  compute selected right and/or left eigenvectors,
!&gt;                  as indicated by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenvectors to be
!&gt;          computed.
!&gt;          The eigenvector corresponding to the j-th eigenvalue is
!&gt;          computed if SELECT(j) = .TRUE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          The upper triangular matrix T.  T is modified, but restored
!&gt;          on exit.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the unitary matrix Q of
!&gt;          Schur vectors returned by ZHSEQR).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VL, in the same order as their
!&gt;                           eigenvalues.
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1, and if SIDE = 'L' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Q (usually the unitary matrix Q of
!&gt;          Schur vectors returned by ZHSEQR).
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of T;
!&gt;          if HOWMNY = 'B', the matrix Q*X;
!&gt;          if HOWMNY = 'S', the right eigenvectors of T specified by
!&gt;                           SELECT, stored consecutively in the columns
!&gt;                           of VR, in the same order as their
!&gt;                           eigenvalues.
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1, and if SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.
!&gt;          If HOWMNY = 'A' or 'B', M is set to N.
!&gt;          Each selected eigenvector occupies one column.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of array WORK. LWORK &gt;= max(1,2*N).
!&gt;          For optimum performance, LWORK &gt;= N + 2*N*NB, where NB is
!&gt;          the optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (LRWORK)
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of array RWORK. LRWORK &gt;= max(1,N).
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the RWORK array, returns
!&gt;          this value as the first entry of the RWORK array, and no error
!&gt;          message related to LRWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The algorithm used in this program is basically backward (forward)
!&gt;  substitution, with scaling to make the the code robust against
!&gt;  possible overflow.
!&gt;
!&gt;  Each eigenvector is normalized so that the element of largest
!&gt;  magnitude has magnitude 1; here the magnitude of a complex number
!&gt;  (x,y) is taken to be |x| + |y|.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
