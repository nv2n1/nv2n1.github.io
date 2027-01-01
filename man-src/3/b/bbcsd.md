---
title: "bbcsd(3)"
name: "bbcsd"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bbcsd/"
description: "bbcsd – bbcsd: ??"
---

<p>bbcsd – bbcsd: ??</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cbbcsd (jobu1, jobu2, jobv1t, jobv2t, trans, m, p, q, theta, phi, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, b11d, b11e, b12d, b12e, b21d, b21e, b22d, b22e, rwork, lrwork, info) CBBCSD subroutine dbbcsd (jobu1, jobu2, jobv1t, jobv2t, trans, m, p, q, theta, phi, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, b11d, b11e, b12d, b12e, b21d, b21e, b22d, b22e, work, lwork, info) DBBCSD subroutine sbbcsd (jobu1, jobu2, jobv1t, jobv2t, trans, m, p, q, theta, phi, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, b11d, b11e, b12d, b12e, b21d, b21e, b22d, b22e, work, lwork, info) SBBCSD subroutine zbbcsd (jobu1, jobu2, jobv1t, jobv2t, trans, m, p, q, theta, phi, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, b11d, b11e, b12d, b12e, b21d, b21e, b22d, b22e, rwork, lrwork, info) ZBBCSD</p> <h2>Function Documentation</h2> <h3>subroutine cbbcsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, integer m, integer p, integer q, real, dimension( * ) theta, real, dimension( * ) phi, complex, dimension( ldu1, * ) u1, integer ldu1, complex, dimension( ldu2, * ) u2, integer ldu2, complex, dimension( ldv1t, * ) v1t, integer ldv1t, complex, dimension( ldv2t, * ) v2t, integer ldv2t, real, dimension( * ) b11d, real, dimension( * ) b11e, real, dimension( * ) b12d, real, dimension( * ) b12e, real, dimension( * ) b21d, real, dimension( * ) b21e, real, dimension( * ) b22d, real, dimension( * ) b22e, real, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b>CBBCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CBBCSD computes the CS decomposition of a unitary matrix in
!&gt; bidiagonal-block form,
!&gt;
!&gt;
!&gt;     [ B11 | B12 0  0 ]
!&gt;     [  0  |  0 -I  0 ]
!&gt; X = [----------------]
!&gt;     [ B21 | B22 0  0 ]
!&gt;     [  0  |  0  0  I ]
!&gt;
!&gt;                               [  C | -S  0  0 ]
!&gt;                   [ U1 |    ] [  0 |  0 -I  0 ] [ V1 |    ]**H
!&gt;                 = [---------] [---------------] [---------]   .
!&gt;                   [    | U2 ] [  S |  C  0  0 ] [    | V2 ]
!&gt;                               [  0 |  0  0  I ]
!&gt;
!&gt; X is M-by-M, its top-left block is P-by-Q, and Q must be no larger
!&gt; than P, M-P, or M-Q. (If Q is not the smallest index, then X must be
!&gt; transposed and/or permuted. This can be done in constant time using
!&gt; the TRANS and SIGNS options. See CUNCSD for details.)
!&gt;
!&gt; The bidiagonal matrices B11, B12, B21, and B22 are represented
!&gt; implicitly by angles THETA(1:Q) and PHI(1:Q-1).
!&gt;
!&gt; The unitary matrices U1, U2, V1T, and V2T are input/output.
!&gt; The input matrices are pre- or post-multiplied by the appropriate
!&gt; singular vector matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is updated;
!&gt;          otherwise:  U1 is not updated.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is updated;
!&gt;          otherwise:  U2 is not updated.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is updated;
!&gt;          otherwise:  V1T is not updated.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is updated;
!&gt;          otherwise:  V2T is not updated.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X, the unitary matrix in
!&gt;          bidiagonal-block form.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in the top-left block of X. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in the top-left block of X.
!&gt;          0 &lt;= Q &lt;= MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (Q)
!&gt;          On entry, the angles THETA(1),...,THETA(Q) that, along with
!&gt;          PHI(1), ...,PHI(Q-1), define the matrix in bidiagonal-block
!&gt;          form. On exit, the angles whose cosines and sines define the
!&gt;          diagonal blocks in the CS decomposition.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is REAL array, dimension (Q-1)
!&gt;          The angles PHI(1),...,PHI(Q-1) that, along with THETA(1),...,
!&gt;          THETA(Q), define the matrix in bidiagonal-block form.
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is COMPLEX array, dimension (LDU1,P)
!&gt;          On entry, a P-by-P matrix. On exit, U1 is postmultiplied
!&gt;          by the left singular vector matrix common to [ B11 ; 0 ] and
!&gt;          [ B12 0 0 ; 0 -I 0 0 ].
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of the array U1, LDU1 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is COMPLEX array, dimension (LDU2,M-P)
!&gt;          On entry, an (M-P)-by-(M-P) matrix. On exit, U2 is
!&gt;          postmultiplied by the left singular vector matrix common to
!&gt;          [ B21 ; 0 ] and [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of the array U2, LDU2 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is COMPLEX array, dimension (LDV1T,Q)
!&gt;          On entry, a Q-by-Q matrix. On exit, V1T is premultiplied
!&gt;          by the conjugate transpose of the right singular vector
!&gt;          matrix common to [ B11 ; 0 ] and [ B21 ; 0 ].
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of the array V1T, LDV1T &gt;= MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is COMPLEX array, dimension (LDV2T,M-Q)
!&gt;          On entry, an (M-Q)-by-(M-Q) matrix. On exit, V2T is
!&gt;          premultiplied by the conjugate transpose of the right
!&gt;          singular vector matrix common to [ B12 0 0 ; 0 -I 0 ] and
!&gt;          [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of the array V2T, LDV2T &gt;= MAX(1,M-Q).
!&gt; </pre>
<p><i>B11D</i></p>

<pre>!&gt;          B11D is REAL array, dimension (Q)
!&gt;          When CBBCSD converges, B11D contains the cosines of THETA(1),
!&gt;          ..., THETA(Q). If CBBCSD fails to converge, then B11D
!&gt;          contains the diagonal of the partially reduced top-left
!&gt;          block.
!&gt; </pre>
<p><i>B11E</i></p>

<pre>!&gt;          B11E is REAL array, dimension (Q-1)
!&gt;          When CBBCSD converges, B11E contains zeros. If CBBCSD fails
!&gt;          to converge, then B11E contains the superdiagonal of the
!&gt;          partially reduced top-left block.
!&gt; </pre>
<p><i>B12D</i></p>

<pre>!&gt;          B12D is REAL array, dimension (Q)
!&gt;          When CBBCSD converges, B12D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If CBBCSD fails to converge, then
!&gt;          B12D contains the diagonal of the partially reduced top-right
!&gt;          block.
!&gt; </pre>
<p><i>B12E</i></p>

<pre>!&gt;          B12E is REAL array, dimension (Q-1)
!&gt;          When CBBCSD converges, B12E contains zeros. If CBBCSD fails
!&gt;          to converge, then B12E contains the subdiagonal of the
!&gt;          partially reduced top-right block.
!&gt; </pre>
<p><i>B21D</i></p>

<pre>!&gt;          B21D is REAL array, dimension (Q)
!&gt;          When CBBCSD converges, B21D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If CBBCSD fails to converge, then
!&gt;          B21D contains the diagonal of the partially reduced bottom-left
!&gt;          block.
!&gt; </pre>
<p><i>B21E</i></p>

<pre>!&gt;          B21E is REAL array, dimension (Q-1)
!&gt;          When CBBCSD converges, B21E contains zeros. If CBBCSD fails
!&gt;          to converge, then B21E contains the subdiagonal of the
!&gt;          partially reduced bottom-left block.
!&gt; </pre>
<p><i>B22D</i></p>

<pre>!&gt;          B22D is REAL array, dimension (Q)
!&gt;          When CBBCSD converges, B22D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If CBBCSD fails to converge, then
!&gt;          B22D contains the diagonal of the partially reduced bottom-right
!&gt;          block.
!&gt; </pre>
<p><i>B22E</i></p>

<pre>!&gt;          B22E is REAL array, dimension (Q-1)
!&gt;          When CBBCSD converges, B22E contains zeros. If CBBCSD fails
!&gt;          to converge, then B22E contains the subdiagonal of the
!&gt;          partially reduced bottom-right block.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK. LRWORK &gt;= MAX(1,8*Q).
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the RWORK array,
!&gt;          returns this value as the first entry of the work array, and
!&gt;          no error message related to LRWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if CBBCSD did not converge, INFO specifies the number
!&gt;                of nonzero entries in PHI, and B11D, B11E, etc.,
!&gt;                contain the partially reduced matrix.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  REAL, default = MAX(10,MIN(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          Angles THETA(i), PHI(i) are rounded to 0 or PI/2 when they
!&gt;          are within TOLMUL*EPS of either bound.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dbbcsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, integer m, integer p, integer q, double precision, dimension( * ) theta, double precision, dimension( * ) phi, double precision, dimension( ldu1, * ) u1, integer ldu1, double precision, dimension( ldu2, * ) u2, integer ldu2, double precision, dimension( ldv1t, * ) v1t, integer ldv1t, double precision, dimension( ldv2t, * ) v2t, integer ldv2t, double precision, dimension( * ) b11d, double precision, dimension( * ) b11e, double precision, dimension( * ) b12d, double precision, dimension( * ) b12e, double precision, dimension( * ) b21d, double precision, dimension( * ) b21e, double precision, dimension( * ) b22d, double precision, dimension( * ) b22e, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DBBCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DBBCSD computes the CS decomposition of an orthogonal matrix in
!&gt; bidiagonal-block form,
!&gt;
!&gt;
!&gt;     [ B11 | B12 0  0 ]
!&gt;     [  0  |  0 -I  0 ]
!&gt; X = [----------------]
!&gt;     [ B21 | B22 0  0 ]
!&gt;     [  0  |  0  0  I ]
!&gt;
!&gt;                               [  C | -S  0  0 ]
!&gt;                   [ U1 |    ] [  0 |  0 -I  0 ] [ V1 |    ]**T
!&gt;                 = [---------] [---------------] [---------]   .
!&gt;                   [    | U2 ] [  S |  C  0  0 ] [    | V2 ]
!&gt;                               [  0 |  0  0  I ]
!&gt;
!&gt; X is M-by-M, its top-left block is P-by-Q, and Q must be no larger
!&gt; than P, M-P, or M-Q. (If Q is not the smallest index, then X must be
!&gt; transposed and/or permuted. This can be done in constant time using
!&gt; the TRANS and SIGNS options. See DORCSD for details.)
!&gt;
!&gt; The bidiagonal matrices B11, B12, B21, and B22 are represented
!&gt; implicitly by angles THETA(1:Q) and PHI(1:Q-1).
!&gt;
!&gt; The orthogonal matrices U1, U2, V1T, and V2T are input/output.
!&gt; The input matrices are pre- or post-multiplied by the appropriate
!&gt; singular vector matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is updated;
!&gt;          otherwise:  U1 is not updated.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is updated;
!&gt;          otherwise:  U2 is not updated.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is updated;
!&gt;          otherwise:  V1T is not updated.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is updated;
!&gt;          otherwise:  V2T is not updated.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X, the orthogonal matrix in
!&gt;          bidiagonal-block form.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in the top-left block of X. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in the top-left block of X.
!&gt;          0 &lt;= Q &lt;= MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (Q)
!&gt;          On entry, the angles THETA(1),...,THETA(Q) that, along with
!&gt;          PHI(1), ...,PHI(Q-1), define the matrix in bidiagonal-block
!&gt;          form. On exit, the angles whose cosines and sines define the
!&gt;          diagonal blocks in the CS decomposition.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          The angles PHI(1),...,PHI(Q-1) that, along with THETA(1),...,
!&gt;          THETA(Q), define the matrix in bidiagonal-block form.
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is DOUBLE PRECISION array, dimension (LDU1,P)
!&gt;          On entry, a P-by-P matrix. On exit, U1 is postmultiplied
!&gt;          by the left singular vector matrix common to [ B11 ; 0 ] and
!&gt;          [ B12 0 0 ; 0 -I 0 0 ].
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of the array U1, LDU1 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is DOUBLE PRECISION array, dimension (LDU2,M-P)
!&gt;          On entry, an (M-P)-by-(M-P) matrix. On exit, U2 is
!&gt;          postmultiplied by the left singular vector matrix common to
!&gt;          [ B21 ; 0 ] and [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of the array U2, LDU2 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is DOUBLE PRECISION array, dimension (LDV1T,Q)
!&gt;          On entry, a Q-by-Q matrix. On exit, V1T is premultiplied
!&gt;          by the transpose of the right singular vector
!&gt;          matrix common to [ B11 ; 0 ] and [ B21 ; 0 ].
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of the array V1T, LDV1T &gt;= MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is DOUBLE PRECISION array, dimension (LDV2T,M-Q)
!&gt;          On entry, an (M-Q)-by-(M-Q) matrix. On exit, V2T is
!&gt;          premultiplied by the transpose of the right
!&gt;          singular vector matrix common to [ B12 0 0 ; 0 -I 0 ] and
!&gt;          [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of the array V2T, LDV2T &gt;= MAX(1,M-Q).
!&gt; </pre>
<p><i>B11D</i></p>

<pre>!&gt;          B11D is DOUBLE PRECISION array, dimension (Q)
!&gt;          When DBBCSD converges, B11D contains the cosines of THETA(1),
!&gt;          ..., THETA(Q). If DBBCSD fails to converge, then B11D
!&gt;          contains the diagonal of the partially reduced top-left
!&gt;          block.
!&gt; </pre>
<p><i>B11E</i></p>

<pre>!&gt;          B11E is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          When DBBCSD converges, B11E contains zeros. If DBBCSD fails
!&gt;          to converge, then B11E contains the superdiagonal of the
!&gt;          partially reduced top-left block.
!&gt; </pre>
<p><i>B12D</i></p>

<pre>!&gt;          B12D is DOUBLE PRECISION array, dimension (Q)
!&gt;          When DBBCSD converges, B12D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If DBBCSD fails to converge, then
!&gt;          B12D contains the diagonal of the partially reduced top-right
!&gt;          block.
!&gt; </pre>
<p><i>B12E</i></p>

<pre>!&gt;          B12E is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          When DBBCSD converges, B12E contains zeros. If DBBCSD fails
!&gt;          to converge, then B12E contains the subdiagonal of the
!&gt;          partially reduced top-right block.
!&gt; </pre>
<p><i>B21D</i></p>

<pre>!&gt;          B21D is DOUBLE PRECISION  array, dimension (Q)
!&gt;          When DBBCSD converges, B21D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If DBBCSD fails to converge, then
!&gt;          B21D contains the diagonal of the partially reduced bottom-left
!&gt;          block.
!&gt; </pre>
<p><i>B21E</i></p>

<pre>!&gt;          B21E is DOUBLE PRECISION  array, dimension (Q-1)
!&gt;          When DBBCSD converges, B21E contains zeros. If DBBCSD fails
!&gt;          to converge, then B21E contains the subdiagonal of the
!&gt;          partially reduced bottom-left block.
!&gt; </pre>
<p><i>B22D</i></p>

<pre>!&gt;          B22D is DOUBLE PRECISION  array, dimension (Q)
!&gt;          When DBBCSD converges, B22D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If DBBCSD fails to converge, then
!&gt;          B22D contains the diagonal of the partially reduced bottom-right
!&gt;          block.
!&gt; </pre>
<p><i>B22E</i></p>

<pre>!&gt;          B22E is DOUBLE PRECISION  array, dimension (Q-1)
!&gt;          When DBBCSD converges, B22E contains zeros. If DBBCSD fails
!&gt;          to converge, then B22E contains the subdiagonal of the
!&gt;          partially reduced bottom-right block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,8*Q).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the work array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if DBBCSD did not converge, INFO specifies the number
!&gt;                of nonzero entries in PHI, and B11D, B11E, etc.,
!&gt;                contain the partially reduced matrix.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  DOUBLE PRECISION, default = MAX(10,MIN(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          Angles THETA(i), PHI(i) are rounded to 0 or PI/2 when they
!&gt;          are within TOLMUL*EPS of either bound.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sbbcsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, integer m, integer p, integer q, real, dimension( * ) theta, real, dimension( * ) phi, real, dimension( ldu1, * ) u1, integer ldu1, real, dimension( ldu2, * ) u2, integer ldu2, real, dimension( ldv1t, * ) v1t, integer ldv1t, real, dimension( ldv2t, * ) v2t, integer ldv2t, real, dimension( * ) b11d, real, dimension( * ) b11e, real, dimension( * ) b12d, real, dimension( * ) b12e, real, dimension( * ) b21d, real, dimension( * ) b21e, real, dimension( * ) b22d, real, dimension( * ) b22e, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SBBCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SBBCSD computes the CS decomposition of an orthogonal matrix in
!&gt; bidiagonal-block form,
!&gt;
!&gt;
!&gt;     [ B11 | B12 0  0 ]
!&gt;     [  0  |  0 -I  0 ]
!&gt; X = [----------------]
!&gt;     [ B21 | B22 0  0 ]
!&gt;     [  0  |  0  0  I ]
!&gt;
!&gt;                               [  C | -S  0  0 ]
!&gt;                   [ U1 |    ] [  0 |  0 -I  0 ] [ V1 |    ]**T
!&gt;                 = [---------] [---------------] [---------]   .
!&gt;                   [    | U2 ] [  S |  C  0  0 ] [    | V2 ]
!&gt;                               [  0 |  0  0  I ]
!&gt;
!&gt; X is M-by-M, its top-left block is P-by-Q, and Q must be no larger
!&gt; than P, M-P, or M-Q. (If Q is not the smallest index, then X must be
!&gt; transposed and/or permuted. This can be done in constant time using
!&gt; the TRANS and SIGNS options. See SORCSD for details.)
!&gt;
!&gt; The bidiagonal matrices B11, B12, B21, and B22 are represented
!&gt; implicitly by angles THETA(1:Q) and PHI(1:Q-1).
!&gt;
!&gt; The orthogonal matrices U1, U2, V1T, and V2T are input/output.
!&gt; The input matrices are pre- or post-multiplied by the appropriate
!&gt; singular vector matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is updated;
!&gt;          otherwise:  U1 is not updated.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is updated;
!&gt;          otherwise:  U2 is not updated.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is updated;
!&gt;          otherwise:  V1T is not updated.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is updated;
!&gt;          otherwise:  V2T is not updated.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X, the orthogonal matrix in
!&gt;          bidiagonal-block form.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in the top-left block of X. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in the top-left block of X.
!&gt;          0 &lt;= Q &lt;= MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (Q)
!&gt;          On entry, the angles THETA(1),...,THETA(Q) that, along with
!&gt;          PHI(1), ...,PHI(Q-1), define the matrix in bidiagonal-block
!&gt;          form. On exit, the angles whose cosines and sines define the
!&gt;          diagonal blocks in the CS decomposition.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is REAL array, dimension (Q-1)
!&gt;          The angles PHI(1),...,PHI(Q-1) that, along with THETA(1),...,
!&gt;          THETA(Q), define the matrix in bidiagonal-block form.
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is REAL array, dimension (LDU1,P)
!&gt;          On entry, a P-by-P matrix. On exit, U1 is postmultiplied
!&gt;          by the left singular vector matrix common to [ B11 ; 0 ] and
!&gt;          [ B12 0 0 ; 0 -I 0 0 ].
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of the array U1, LDU1 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is REAL array, dimension (LDU2,M-P)
!&gt;          On entry, an (M-P)-by-(M-P) matrix. On exit, U2 is
!&gt;          postmultiplied by the left singular vector matrix common to
!&gt;          [ B21 ; 0 ] and [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of the array U2, LDU2 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is REAL array, dimension (LDV1T,Q)
!&gt;          On entry, a Q-by-Q matrix. On exit, V1T is premultiplied
!&gt;          by the transpose of the right singular vector
!&gt;          matrix common to [ B11 ; 0 ] and [ B21 ; 0 ].
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of the array V1T, LDV1T &gt;= MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is REAL array, dimension (LDV2T,M-Q)
!&gt;          On entry, an (M-Q)-by-(M-Q) matrix. On exit, V2T is
!&gt;          premultiplied by the transpose of the right
!&gt;          singular vector matrix common to [ B12 0 0 ; 0 -I 0 ] and
!&gt;          [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of the array V2T, LDV2T &gt;= MAX(1,M-Q).
!&gt; </pre>
<p><i>B11D</i></p>

<pre>!&gt;          B11D is REAL array, dimension (Q)
!&gt;          When SBBCSD converges, B11D contains the cosines of THETA(1),
!&gt;          ..., THETA(Q). If SBBCSD fails to converge, then B11D
!&gt;          contains the diagonal of the partially reduced top-left
!&gt;          block.
!&gt; </pre>
<p><i>B11E</i></p>

<pre>!&gt;          B11E is REAL array, dimension (Q-1)
!&gt;          When SBBCSD converges, B11E contains zeros. If SBBCSD fails
!&gt;          to converge, then B11E contains the superdiagonal of the
!&gt;          partially reduced top-left block.
!&gt; </pre>
<p><i>B12D</i></p>

<pre>!&gt;          B12D is REAL array, dimension (Q)
!&gt;          When SBBCSD converges, B12D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If SBBCSD fails to converge, then
!&gt;          B12D contains the diagonal of the partially reduced top-right
!&gt;          block.
!&gt; </pre>
<p><i>B12E</i></p>

<pre>!&gt;          B12E is REAL array, dimension (Q-1)
!&gt;          When SBBCSD converges, B12E contains zeros. If SBBCSD fails
!&gt;          to converge, then B12E contains the subdiagonal of the
!&gt;          partially reduced top-right block.
!&gt; </pre>
<p><i>B21D</i></p>

<pre>!&gt;          B21D is REAL array, dimension (Q)
!&gt;          When SBBCSD converges, B21D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If SBBCSD fails to converge, then
!&gt;          B21D contains the diagonal of the partially reduced bottom-left
!&gt;          block.
!&gt; </pre>
<p><i>B21E</i></p>

<pre>!&gt;          B21E is REAL array, dimension (Q-1)
!&gt;          When SBBCSD converges, B21E contains zeros. If SBBCSD fails
!&gt;          to converge, then B21E contains the subdiagonal of the
!&gt;          partially reduced bottom-left block.
!&gt; </pre>
<p><i>B22D</i></p>

<pre>!&gt;          B22D is REAL array, dimension (Q)
!&gt;          When SBBCSD converges, B22D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If SBBCSD fails to converge, then
!&gt;          B22D contains the diagonal of the partially reduced bottom-right
!&gt;          block.
!&gt; </pre>
<p><i>B22E</i></p>

<pre>!&gt;          B22E is REAL array, dimension (Q-1)
!&gt;          When SBBCSD converges, B22E contains zeros. If SBBCSD fails
!&gt;          to converge, then B22E contains the subdiagonal of the
!&gt;          partially reduced bottom-right block.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= MAX(1,8*Q).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the WORK array,
!&gt;          returns this value as the first entry of the work array, and
!&gt;          no error message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if SBBCSD did not converge, INFO specifies the number
!&gt;                of nonzero entries in PHI, and B11D, B11E, etc.,
!&gt;                contain the partially reduced matrix.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  REAL, default = MAX(10,MIN(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          Angles THETA(i), PHI(i) are rounded to 0 or PI/2 when they
!&gt;          are within TOLMUL*EPS of either bound.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zbbcsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, integer m, integer p, integer q, double precision, dimension( * ) theta, double precision, dimension( * ) phi, complex*16, dimension( ldu1, * ) u1, integer ldu1, complex*16, dimension( ldu2, * ) u2, integer ldu2, complex*16, dimension( ldv1t, * ) v1t, integer ldv1t, complex*16, dimension( ldv2t, * ) v2t, integer ldv2t, double precision, dimension( * ) b11d, double precision, dimension( * ) b11e, double precision, dimension( * ) b12d, double precision, dimension( * ) b12e, double precision, dimension( * ) b21d, double precision, dimension( * ) b21e, double precision, dimension( * ) b22d, double precision, dimension( * ) b22e, double precision, dimension( * ) rwork, integer lrwork, integer info)</h3>
<p><b>ZBBCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZBBCSD computes the CS decomposition of a unitary matrix in
!&gt; bidiagonal-block form,
!&gt;
!&gt;
!&gt;     [ B11 | B12 0  0 ]
!&gt;     [  0  |  0 -I  0 ]
!&gt; X = [----------------]
!&gt;     [ B21 | B22 0  0 ]
!&gt;     [  0  |  0  0  I ]
!&gt;
!&gt;                               [  C | -S  0  0 ]
!&gt;                   [ U1 |    ] [  0 |  0 -I  0 ] [ V1 |    ]**H
!&gt;                 = [---------] [---------------] [---------]   .
!&gt;                   [    | U2 ] [  S |  C  0  0 ] [    | V2 ]
!&gt;                               [  0 |  0  0  I ]
!&gt;
!&gt; X is M-by-M, its top-left block is P-by-Q, and Q must be no larger
!&gt; than P, M-P, or M-Q. (If Q is not the smallest index, then X must be
!&gt; transposed and/or permuted. This can be done in constant time using
!&gt; the TRANS and SIGNS options. See ZUNCSD for details.)
!&gt;
!&gt; The bidiagonal matrices B11, B12, B21, and B22 are represented
!&gt; implicitly by angles THETA(1:Q) and PHI(1:Q-1).
!&gt;
!&gt; The unitary matrices U1, U2, V1T, and V2T are input/output.
!&gt; The input matrices are pre- or post-multiplied by the appropriate
!&gt; singular vector matrices.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is updated;
!&gt;          otherwise:  U1 is not updated.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is updated;
!&gt;          otherwise:  U2 is not updated.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is updated;
!&gt;          otherwise:  V1T is not updated.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is updated;
!&gt;          otherwise:  V2T is not updated.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X, the unitary matrix in
!&gt;          bidiagonal-block form.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in the top-left block of X. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in the top-left block of X.
!&gt;          0 &lt;= Q &lt;= MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (Q)
!&gt;          On entry, the angles THETA(1),...,THETA(Q) that, along with
!&gt;          PHI(1), ...,PHI(Q-1), define the matrix in bidiagonal-block
!&gt;          form. On exit, the angles whose cosines and sines define the
!&gt;          diagonal blocks in the CS decomposition.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          The angles PHI(1),...,PHI(Q-1) that, along with THETA(1),...,
!&gt;          THETA(Q), define the matrix in bidiagonal-block form.
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is COMPLEX*16 array, dimension (LDU1,P)
!&gt;          On entry, a P-by-P matrix. On exit, U1 is postmultiplied
!&gt;          by the left singular vector matrix common to [ B11 ; 0 ] and
!&gt;          [ B12 0 0 ; 0 -I 0 0 ].
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of the array U1, LDU1 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is COMPLEX*16 array, dimension (LDU2,M-P)
!&gt;          On entry, an (M-P)-by-(M-P) matrix. On exit, U2 is
!&gt;          postmultiplied by the left singular vector matrix common to
!&gt;          [ B21 ; 0 ] and [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of the array U2, LDU2 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is COMPLEX*16 array, dimension (LDV1T,Q)
!&gt;          On entry, a Q-by-Q matrix. On exit, V1T is premultiplied
!&gt;          by the conjugate transpose of the right singular vector
!&gt;          matrix common to [ B11 ; 0 ] and [ B21 ; 0 ].
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of the array V1T, LDV1T &gt;= MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is COMPLEX*16 array, dimension (LDV2T,M-Q)
!&gt;          On entry, an (M-Q)-by-(M-Q) matrix. On exit, V2T is
!&gt;          premultiplied by the conjugate transpose of the right
!&gt;          singular vector matrix common to [ B12 0 0 ; 0 -I 0 ] and
!&gt;          [ B22 0 0 ; 0 0 I ].
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of the array V2T, LDV2T &gt;= MAX(1,M-Q).
!&gt; </pre>
<p><i>B11D</i></p>

<pre>!&gt;          B11D is DOUBLE PRECISION array, dimension (Q)
!&gt;          When ZBBCSD converges, B11D contains the cosines of THETA(1),
!&gt;          ..., THETA(Q). If ZBBCSD fails to converge, then B11D
!&gt;          contains the diagonal of the partially reduced top-left
!&gt;          block.
!&gt; </pre>
<p><i>B11E</i></p>

<pre>!&gt;          B11E is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          When ZBBCSD converges, B11E contains zeros. If ZBBCSD fails
!&gt;          to converge, then B11E contains the superdiagonal of the
!&gt;          partially reduced top-left block.
!&gt; </pre>
<p><i>B12D</i></p>

<pre>!&gt;          B12D is DOUBLE PRECISION array, dimension (Q)
!&gt;          When ZBBCSD converges, B12D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If ZBBCSD fails to converge, then
!&gt;          B12D contains the diagonal of the partially reduced top-right
!&gt;          block.
!&gt; </pre>
<p><i>B12E</i></p>

<pre>!&gt;          B12E is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          When ZBBCSD converges, B12E contains zeros. If ZBBCSD fails
!&gt;          to converge, then B12E contains the subdiagonal of the
!&gt;          partially reduced top-right block.
!&gt; </pre>
<p><i>B21D</i></p>

<pre>!&gt;          B21D is DOUBLE PRECISION array, dimension (Q)
!&gt;          When ZBBCSD converges, B21D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If ZBBCSD fails to converge, then
!&gt;          B21D contains the diagonal of the partially reduced bottom-left
!&gt;          block.
!&gt; </pre>
<p><i>B21E</i></p>

<pre>!&gt;          B21E is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          When ZBBCSD converges, B21E contains zeros. If ZBBCSD fails
!&gt;          to converge, then B21E contains the subdiagonal of the
!&gt;          partially reduced bottom-left block.
!&gt; </pre>
<p><i>B22D</i></p>

<pre>!&gt;          B22D is DOUBLE PRECISION array, dimension (Q)
!&gt;          When ZBBCSD converges, B22D contains the negative sines of
!&gt;          THETA(1), ..., THETA(Q). If ZBBCSD fails to converge, then
!&gt;          B22D contains the diagonal of the partially reduced bottom-right
!&gt;          block.
!&gt; </pre>
<p><i>B22E</i></p>

<pre>!&gt;          B22E is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          When ZBBCSD converges, B22E contains zeros. If ZBBCSD fails
!&gt;          to converge, then B22E contains the subdiagonal of the
!&gt;          partially reduced bottom-right block.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,LRWORK))
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK. LRWORK &gt;= MAX(1,8*Q).
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the RWORK array,
!&gt;          returns this value as the first entry of the work array, and
!&gt;          no error message related to LRWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if ZBBCSD did not converge, INFO specifies the number
!&gt;                of nonzero entries in PHI, and B11D, B11E, etc.,
!&gt;                contain the partially reduced matrix.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  TOLMUL  DOUBLE PRECISION, default = MAX(10,MIN(100,EPS**(-1/8)))
!&gt;          TOLMUL controls the convergence criterion of the QR loop.
!&gt;          Angles THETA(i), PHI(i) are rounded to 0 or PI/2 when they
!&gt;          are within TOLMUL*EPS of either bound.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
