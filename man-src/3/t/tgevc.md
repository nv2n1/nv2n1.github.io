---
title: "tgevc(3)"
name: "tgevc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgevc/"
description: "tgevc – tgevc: eigvec of pair of matrices"
---

<p>tgevc – tgevc: eigvec of pair of matrices</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgevc (side, howmny, select, n, s, lds, p, ldp, vl, ldvl, vr, ldvr, mm, m, work, rwork, info) CTGEVC subroutine dtgevc (side, howmny, select, n, s, lds, p, ldp, vl, ldvl, vr, ldvr, mm, m, work, info) DTGEVC subroutine stgevc (side, howmny, select, n, s, lds, p, ldp, vl, ldvl, vr, ldvr, mm, m, work, info) STGEVC subroutine ztgevc (side, howmny, select, n, s, lds, p, ldp, vl, ldvl, vr, ldvr, mm, m, work, rwork, info) ZTGEVC</p> <h2>Function Documentation</h2> <h3>subroutine ctgevc (character side, character howmny, logical, dimension( * ) select, integer n, complex, dimension( lds, * ) s, integer lds, complex, dimension( ldp, * ) p, integer ldp, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CTGEVC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGEVC computes some or all of the right and/or left eigenvectors of
!&gt; a pair of complex matrices (S,P), where S and P are upper triangular.
!&gt; Matrix pairs of this type are produced by the generalized Schur
!&gt; factorization of a complex matrix pair (A,B):
!&gt;
!&gt;    A = Q*S*Z**H,  B = Q*P*Z**H
!&gt;
!&gt; as computed by CGGHRD + CHGEQZ.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of (S,P)
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;    S*x = w*P*x,  (y**H)*S = w*(y**H)*P,
!&gt;
!&gt; where y**H denotes the conjugate transpose of y.
!&gt; The eigenvalues are not input to this routine, but are computed
!&gt; directly from the diagonal elements of S and P.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of (S,P), or the products Z*X and/or Q*Y,
!&gt; where Z and Q are input matrices.
!&gt; If Q and Z are the unitary factors from the generalized Schur
!&gt; factorization of a matrix pair (A,B), then Z*X and Q*Y
!&gt; are the matrices of right and left eigenvectors of (A,B).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute all right and/or left eigenvectors;
!&gt;          = 'B': compute all right and/or left eigenvectors,
!&gt;                 backtransformed by the matrices in VR and/or VL;
!&gt;          = 'S': compute selected right and/or left eigenvectors,
!&gt;                 specified by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY='S', SELECT specifies the eigenvectors to be
!&gt;          computed.  The eigenvector corresponding to the j-th
!&gt;          eigenvalue is computed if SELECT(j) = .TRUE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices S and P.  N &gt;= 0.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX array, dimension (LDS,N)
!&gt;          The upper triangular matrix S from a generalized Schur
!&gt;          factorization, as computed by CHGEQZ.
!&gt; </pre>
<p><i>LDS</i></p>

<pre>!&gt;          LDS is INTEGER
!&gt;          The leading dimension of array S.  LDS &gt;= max(1,N).
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is COMPLEX array, dimension (LDP,N)
!&gt;          The upper triangular matrix P from a generalized Schur
!&gt;          factorization, as computed by CHGEQZ.  P must have real
!&gt;          diagonal elements.
!&gt; </pre>
<p><i>LDP</i></p>

<pre>!&gt;          LDP is INTEGER
!&gt;          The leading dimension of array P.  LDP &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the unitary matrix Q
!&gt;          of left Schur vectors returned by CHGEQZ).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of (S,P) specified by
!&gt;                      SELECT, stored consecutively in the columns of
!&gt;                      VL, in the same order as their eigenvalues.
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of array VL.  LDVL &gt;= 1, and if
!&gt;          SIDE = 'L' or 'l' or 'B' or 'b', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Z (usually the unitary matrix Z
!&gt;          of right Schur vectors returned by CHGEQZ).
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B', the matrix Z*X;
!&gt;          if HOWMNY = 'S', the right eigenvectors of (S,P) specified by
!&gt;                      SELECT, stored consecutively in the columns of
!&gt;                      VR, in the same order as their eigenvalues.
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1, and if
!&gt;          SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.  If HOWMNY = 'A' or 'B', M
!&gt;          is set to N.  Each selected eigenvector occupies one column.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtgevc (character side, character howmny, logical, dimension( * ) select, integer n, double precision, dimension( lds, * ) s, integer lds, double precision, dimension( ldp, * ) p, integer ldp, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, double precision, dimension( * ) work, integer info)</h3>
<p><b>DTGEVC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGEVC computes some or all of the right and/or left eigenvectors of
!&gt; a pair of real matrices (S,P), where S is a quasi-triangular matrix
!&gt; and P is upper triangular.  Matrix pairs of this type are produced by
!&gt; the generalized Schur factorization of a matrix pair (A,B):
!&gt;
!&gt;    A = Q*S*Z**T,  B = Q*P*Z**T
!&gt;
!&gt; as computed by DGGHRD + DHGEQZ.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of (S,P)
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;    S*x = w*P*x,  (y**H)*S = w*(y**H)*P,
!&gt;
!&gt; where y**H denotes the conjugate transpose of y.
!&gt; The eigenvalues are not input to this routine, but are computed
!&gt; directly from the diagonal blocks of S and P.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of (S,P), or the products Z*X and/or Q*Y,
!&gt; where Z and Q are input matrices.
!&gt; If Q and Z are the orthogonal factors from the generalized Schur
!&gt; factorization of a matrix pair (A,B), then Z*X and Q*Y
!&gt; are the matrices of right and left eigenvectors of (A,B).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute all right and/or left eigenvectors;
!&gt;          = 'B': compute all right and/or left eigenvectors,
!&gt;                 backtransformed by the matrices in VR and/or VL;
!&gt;          = 'S': compute selected right and/or left eigenvectors,
!&gt;                 specified by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY='S', SELECT specifies the eigenvectors to be
!&gt;          computed.  If w(j) is a real eigenvalue, the corresponding
!&gt;          real eigenvector is computed if SELECT(j) is .TRUE..
!&gt;          If w(j) and w(j+1) are the real and imaginary parts of a
!&gt;          complex eigenvalue, the corresponding complex eigenvector
!&gt;          is computed if either SELECT(j) or SELECT(j+1) is .TRUE.,
!&gt;          and on exit SELECT(j) is set to .TRUE. and SELECT(j+1) is
!&gt;          set to .FALSE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices S and P.  N &gt;= 0.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (LDS,N)
!&gt;          The upper quasi-triangular matrix S from a generalized Schur
!&gt;          factorization, as computed by DHGEQZ.
!&gt; </pre>
<p><i>LDS</i></p>

<pre>!&gt;          LDS is INTEGER
!&gt;          The leading dimension of array S.  LDS &gt;= max(1,N).
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is DOUBLE PRECISION array, dimension (LDP,N)
!&gt;          The upper triangular matrix P from a generalized Schur
!&gt;          factorization, as computed by DHGEQZ.
!&gt;          2-by-2 diagonal blocks of P corresponding to 2-by-2 blocks
!&gt;          of S must be in positive diagonal form.
!&gt; </pre>
<p><i>LDP</i></p>

<pre>!&gt;          LDP is INTEGER
!&gt;          The leading dimension of array P.  LDP &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the orthogonal matrix Q
!&gt;          of left Schur vectors returned by DHGEQZ).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of (S,P) specified by
!&gt;                      SELECT, stored consecutively in the columns of
!&gt;                      VL, in the same order as their eigenvalues.
!&gt;
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part, and the second the imaginary part.
!&gt;
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of array VL.  LDVL &gt;= 1, and if
!&gt;          SIDE = 'L' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Z (usually the orthogonal matrix Z
!&gt;          of right Schur vectors returned by DHGEQZ).
!&gt;
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B' or 'b', the matrix Z*X;
!&gt;          if HOWMNY = 'S' or 's', the right eigenvectors of (S,P)
!&gt;                      specified by SELECT, stored consecutively in the
!&gt;                      columns of VR, in the same order as their
!&gt;                      eigenvalues.
!&gt;
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part and the second the imaginary part.
!&gt;
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1, and if
!&gt;          SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.  If HOWMNY = 'A' or 'B', M
!&gt;          is set to N.  Each selected real eigenvector occupies one
!&gt;          column and each selected complex eigenvector occupies two
!&gt;          columns.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (6*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  the 2-by-2 block (INFO:INFO+1) does not have a complex
!&gt;                eigenvalue.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Allocation of workspace:
!&gt;  ---------- -- ---------
!&gt;
!&gt;     WORK( j ) = 1-norm of j-th column of A, above the diagonal
!&gt;     WORK( N+j ) = 1-norm of j-th column of B, above the diagonal
!&gt;     WORK( 2*N+1:3*N ) = real part of eigenvector
!&gt;     WORK( 3*N+1:4*N ) = imaginary part of eigenvector
!&gt;     WORK( 4*N+1:5*N ) = real part of back-transformed eigenvector
!&gt;     WORK( 5*N+1:6*N ) = imaginary part of back-transformed eigenvector
!&gt;
!&gt;  Rowwise vs. columnwise solution methods:
!&gt;  ------- --  ---------- -------- -------
!&gt;
!&gt;  Finding a generalized eigenvector consists basically of solving the
!&gt;  singular triangular system
!&gt;
!&gt;   (A - w B) x = 0     (for right) or:   (A - w B)**H y = 0  (for left)
!&gt;
!&gt;  Consider finding the i-th right eigenvector (assume all eigenvalues
!&gt;  are real). The equation to be solved is:
!&gt;       n                   i
!&gt;  0 = sum  C(j,k) v(k)  = sum  C(j,k) v(k)     for j = i,. . .,1
!&gt;      k=j                 k=j
!&gt;
!&gt;  where  C = (A - w B)  (The components v(i+1:n) are 0.)
!&gt;
!&gt;  The  method is:
!&gt;
!&gt;  (1)  v(i) := 1
!&gt;  for j = i-1,. . .,1:
!&gt;                          i
!&gt;      (2) compute  s = - sum C(j,k) v(k)   and
!&gt;                        k=j+1
!&gt;
!&gt;      (3) v(j) := s / C(j,j)
!&gt;
!&gt;  Step 2 is sometimes called the  step, since it is an
!&gt;  inner product between the j-th row and the portion of the eigenvector
!&gt;  that has been computed so far.
!&gt;
!&gt;  The  method consists basically in doing the sums
!&gt;  for all the rows in parallel.  As each v(j) is computed, the
!&gt;  contribution of v(j) times the j-th column of C is added to the
!&gt;  partial sums.  Since FORTRAN arrays are stored columnwise, this has
!&gt;  the advantage that at each step, the elements of C that are accessed
!&gt;  are adjacent to one another, whereas with the rowwise method, the
!&gt;  elements accessed at a step are spaced LDS (and LDP) words apart.
!&gt;
!&gt;  When finding left eigenvectors, the matrix in question is the
!&gt;  transpose of the one in storage, so the rowwise method then
!&gt;  actually accesses columns of A and B at each step, and so is the
!&gt;  preferred method.
!&gt; </pre> <h3>subroutine stgevc (character side, character howmny, logical, dimension( * ) select, integer n, real, dimension( lds, * ) s, integer lds, real, dimension( ldp, * ) p, integer ldp, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, real, dimension( * ) work, integer info)</h3>
<p><b>STGEVC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGEVC computes some or all of the right and/or left eigenvectors of
!&gt; a pair of real matrices (S,P), where S is a quasi-triangular matrix
!&gt; and P is upper triangular.  Matrix pairs of this type are produced by
!&gt; the generalized Schur factorization of a matrix pair (A,B):
!&gt;
!&gt;    A = Q*S*Z**T,  B = Q*P*Z**T
!&gt;
!&gt; as computed by SGGHRD + SHGEQZ.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of (S,P)
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;    S*x = w*P*x,  (y**H)*S = w*(y**H)*P,
!&gt;
!&gt; where y**H denotes the conjugate transpose of y.
!&gt; The eigenvalues are not input to this routine, but are computed
!&gt; directly from the diagonal blocks of S and P.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of (S,P), or the products Z*X and/or Q*Y,
!&gt; where Z and Q are input matrices.
!&gt; If Q and Z are the orthogonal factors from the generalized Schur
!&gt; factorization of a matrix pair (A,B), then Z*X and Q*Y
!&gt; are the matrices of right and left eigenvectors of (A,B).
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute all right and/or left eigenvectors;
!&gt;          = 'B': compute all right and/or left eigenvectors,
!&gt;                 backtransformed by the matrices in VR and/or VL;
!&gt;          = 'S': compute selected right and/or left eigenvectors,
!&gt;                 specified by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY='S', SELECT specifies the eigenvectors to be
!&gt;          computed.  If w(j) is a real eigenvalue, the corresponding
!&gt;          real eigenvector is computed if SELECT(j) is .TRUE..
!&gt;          If w(j) and w(j+1) are the real and imaginary parts of a
!&gt;          complex eigenvalue, the corresponding complex eigenvector
!&gt;          is computed if either SELECT(j) or SELECT(j+1) is .TRUE.,
!&gt;          and on exit SELECT(j) is set to .TRUE. and SELECT(j+1) is
!&gt;          set to .FALSE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices S and P.  N &gt;= 0.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (LDS,N)
!&gt;          The upper quasi-triangular matrix S from a generalized Schur
!&gt;          factorization, as computed by SHGEQZ.
!&gt; </pre>
<p><i>LDS</i></p>

<pre>!&gt;          LDS is INTEGER
!&gt;          The leading dimension of array S.  LDS &gt;= max(1,N).
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is REAL array, dimension (LDP,N)
!&gt;          The upper triangular matrix P from a generalized Schur
!&gt;          factorization, as computed by SHGEQZ.
!&gt;          2-by-2 diagonal blocks of P corresponding to 2-by-2 blocks
!&gt;          of S must be in positive diagonal form.
!&gt; </pre>
<p><i>LDP</i></p>

<pre>!&gt;          LDP is INTEGER
!&gt;          The leading dimension of array P.  LDP &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the orthogonal matrix Q
!&gt;          of left Schur vectors returned by SHGEQZ).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of (S,P) specified by
!&gt;                      SELECT, stored consecutively in the columns of
!&gt;                      VL, in the same order as their eigenvalues.
!&gt;
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part, and the second the imaginary part.
!&gt;
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of array VL.  LDVL &gt;= 1, and if
!&gt;          SIDE = 'L' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Z (usually the orthogonal matrix Z
!&gt;          of right Schur vectors returned by SHGEQZ).
!&gt;
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B' or 'b', the matrix Z*X;
!&gt;          if HOWMNY = 'S' or 's', the right eigenvectors of (S,P)
!&gt;                      specified by SELECT, stored consecutively in the
!&gt;                      columns of VR, in the same order as their
!&gt;                      eigenvalues.
!&gt;
!&gt;          A complex eigenvector corresponding to a complex eigenvalue
!&gt;          is stored in two consecutive columns, the first holding the
!&gt;          real part and the second the imaginary part.
!&gt;
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1, and if
!&gt;          SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.  If HOWMNY = 'A' or 'B', M
!&gt;          is set to N.  Each selected real eigenvector occupies one
!&gt;          column and each selected complex eigenvector occupies two
!&gt;          columns.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (6*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  the 2-by-2 block (INFO:INFO+1) does not have a complex
!&gt;                eigenvalue.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Allocation of workspace:
!&gt;  ---------- -- ---------
!&gt;
!&gt;     WORK( j ) = 1-norm of j-th column of A, above the diagonal
!&gt;     WORK( N+j ) = 1-norm of j-th column of B, above the diagonal
!&gt;     WORK( 2*N+1:3*N ) = real part of eigenvector
!&gt;     WORK( 3*N+1:4*N ) = imaginary part of eigenvector
!&gt;     WORK( 4*N+1:5*N ) = real part of back-transformed eigenvector
!&gt;     WORK( 5*N+1:6*N ) = imaginary part of back-transformed eigenvector
!&gt;
!&gt;  Rowwise vs. columnwise solution methods:
!&gt;  ------- --  ---------- -------- -------
!&gt;
!&gt;  Finding a generalized eigenvector consists basically of solving the
!&gt;  singular triangular system
!&gt;
!&gt;   (A - w B) x = 0     (for right) or:   (A - w B)**H y = 0  (for left)
!&gt;
!&gt;  Consider finding the i-th right eigenvector (assume all eigenvalues
!&gt;  are real). The equation to be solved is:
!&gt;       n                   i
!&gt;  0 = sum  C(j,k) v(k)  = sum  C(j,k) v(k)     for j = i,. . .,1
!&gt;      k=j                 k=j
!&gt;
!&gt;  where  C = (A - w B)  (The components v(i+1:n) are 0.)
!&gt;
!&gt;  The  method is:
!&gt;
!&gt;  (1)  v(i) := 1
!&gt;  for j = i-1,. . .,1:
!&gt;                          i
!&gt;      (2) compute  s = - sum C(j,k) v(k)   and
!&gt;                        k=j+1
!&gt;
!&gt;      (3) v(j) := s / C(j,j)
!&gt;
!&gt;  Step 2 is sometimes called the  step, since it is an
!&gt;  inner product between the j-th row and the portion of the eigenvector
!&gt;  that has been computed so far.
!&gt;
!&gt;  The  method consists basically in doing the sums
!&gt;  for all the rows in parallel.  As each v(j) is computed, the
!&gt;  contribution of v(j) times the j-th column of C is added to the
!&gt;  partial sums.  Since FORTRAN arrays are stored columnwise, this has
!&gt;  the advantage that at each step, the elements of C that are accessed
!&gt;  are adjacent to one another, whereas with the rowwise method, the
!&gt;  elements accessed at a step are spaced LDS (and LDP) words apart.
!&gt;
!&gt;  When finding left eigenvectors, the matrix in question is the
!&gt;  transpose of the one in storage, so the rowwise method then
!&gt;  actually accesses columns of A and B at each step, and so is the
!&gt;  preferred method.
!&gt; </pre> <h3>subroutine ztgevc (character side, character howmny, logical, dimension( * ) select, integer n, complex*16, dimension( lds, * ) s, integer lds, complex*16, dimension( ldp, * ) p, integer ldp, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, integer mm, integer m, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZTGEVC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGEVC computes some or all of the right and/or left eigenvectors of
!&gt; a pair of complex matrices (S,P), where S and P are upper triangular.
!&gt; Matrix pairs of this type are produced by the generalized Schur
!&gt; factorization of a complex matrix pair (A,B):
!&gt;
!&gt;    A = Q*S*Z**H,  B = Q*P*Z**H
!&gt;
!&gt; as computed by ZGGHRD + ZHGEQZ.
!&gt;
!&gt; The right eigenvector x and the left eigenvector y of (S,P)
!&gt; corresponding to an eigenvalue w are defined by:
!&gt;
!&gt;    S*x = w*P*x,  (y**H)*S = w*(y**H)*P,
!&gt;
!&gt; where y**H denotes the conjugate transpose of y.
!&gt; The eigenvalues are not input to this routine, but are computed
!&gt; directly from the diagonal elements of S and P.
!&gt;
!&gt; This routine returns the matrices X and/or Y of right and left
!&gt; eigenvectors of (S,P), or the products Z*X and/or Q*Y,
!&gt; where Z and Q are input matrices.
!&gt; If Q and Z are the unitary factors from the generalized Schur
!&gt; factorization of a matrix pair (A,B), then Z*X and Q*Y
!&gt; are the matrices of right and left eigenvectors of (A,B).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R': compute right eigenvectors only;
!&gt;          = 'L': compute left eigenvectors only;
!&gt;          = 'B': compute both right and left eigenvectors.
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute all right and/or left eigenvectors;
!&gt;          = 'B': compute all right and/or left eigenvectors,
!&gt;                 backtransformed by the matrices in VR and/or VL;
!&gt;          = 'S': compute selected right and/or left eigenvectors,
!&gt;                 specified by the logical array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY='S', SELECT specifies the eigenvectors to be
!&gt;          computed.  The eigenvector corresponding to the j-th
!&gt;          eigenvalue is computed if SELECT(j) = .TRUE..
!&gt;          Not referenced if HOWMNY = 'A' or 'B'.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices S and P.  N &gt;= 0.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX*16 array, dimension (LDS,N)
!&gt;          The upper triangular matrix S from a generalized Schur
!&gt;          factorization, as computed by ZHGEQZ.
!&gt; </pre>
<p><i>LDS</i></p>

<pre>!&gt;          LDS is INTEGER
!&gt;          The leading dimension of array S.  LDS &gt;= max(1,N).
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is COMPLEX*16 array, dimension (LDP,N)
!&gt;          The upper triangular matrix P from a generalized Schur
!&gt;          factorization, as computed by ZHGEQZ.  P must have real
!&gt;          diagonal elements.
!&gt; </pre>
<p><i>LDP</i></p>

<pre>!&gt;          LDP is INTEGER
!&gt;          The leading dimension of array P.  LDP &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,MM)
!&gt;          On entry, if SIDE = 'L' or 'B' and HOWMNY = 'B', VL must
!&gt;          contain an N-by-N matrix Q (usually the unitary matrix Q
!&gt;          of left Schur vectors returned by ZHGEQZ).
!&gt;          On exit, if SIDE = 'L' or 'B', VL contains:
!&gt;          if HOWMNY = 'A', the matrix Y of left eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B', the matrix Q*Y;
!&gt;          if HOWMNY = 'S', the left eigenvectors of (S,P) specified by
!&gt;                      SELECT, stored consecutively in the columns of
!&gt;                      VL, in the same order as their eigenvalues.
!&gt;          Not referenced if SIDE = 'R'.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of array VL.  LDVL &gt;= 1, and if
!&gt;          SIDE = 'L' or 'l' or 'B' or 'b', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,MM)
!&gt;          On entry, if SIDE = 'R' or 'B' and HOWMNY = 'B', VR must
!&gt;          contain an N-by-N matrix Z (usually the unitary matrix Z
!&gt;          of right Schur vectors returned by ZHGEQZ).
!&gt;          On exit, if SIDE = 'R' or 'B', VR contains:
!&gt;          if HOWMNY = 'A', the matrix X of right eigenvectors of (S,P);
!&gt;          if HOWMNY = 'B', the matrix Z*X;
!&gt;          if HOWMNY = 'S', the right eigenvectors of (S,P) specified by
!&gt;                      SELECT, stored consecutively in the columns of
!&gt;                      VR, in the same order as their eigenvalues.
!&gt;          Not referenced if SIDE = 'L'.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1, and if
!&gt;          SIDE = 'R' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns in the arrays VL and/or VR actually
!&gt;          used to store the eigenvectors.  If HOWMNY = 'A' or 'B', M
!&gt;          is set to N.  Each selected eigenvector occupies one column.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
