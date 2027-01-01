---
title: "uncsd(3)"
name: "uncsd"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uncsd/"
description: "uncsd – {un,or}csd: ??"
---

<p>uncsd – {un,or}csd: ??</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine cuncsd (jobu1, jobu2, jobv1t, jobv2t, trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, work, lwork, rwork, lrwork, iwork, info) CUNCSD recursive subroutine dorcsd (jobu1, jobu2, jobv1t, jobv2t, trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, work, lwork, iwork, info) DORCSD recursive subroutine sorcsd (jobu1, jobu2, jobv1t, jobv2t, trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, work, lwork, iwork, info) SORCSD recursive subroutine zuncsd (jobu1, jobu2, jobv1t, jobv2t, trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, u1, ldu1, u2, ldu2, v1t, ldv1t, v2t, ldv2t, work, lwork, rwork, lrwork, iwork, info) ZUNCSD</p> <h2>Function Documentation</h2> <h3>recursive subroutine cuncsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, character signs, integer m, integer p, integer q, complex, dimension( ldx11, * ) x11, integer ldx11, complex, dimension( ldx12, * ) x12, integer ldx12, complex, dimension( ldx21, * ) x21, integer ldx21, complex, dimension( ldx22, * ) x22, integer ldx22, real, dimension( * ) theta, complex, dimension( ldu1, * ) u1, integer ldu1, complex, dimension( ldu2, * ) u2, integer ldu2, complex, dimension( ldv1t, * ) v1t, integer ldv1t, complex, dimension( ldv2t, * ) v2t, integer ldv2t, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CUNCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNCSD computes the CS decomposition of an M-by-M partitioned
!&gt; unitary matrix X:
!&gt;
!&gt;                                 [  I  0  0 |  0  0  0 ]
!&gt;                                 [  0  C  0 |  0 -S  0 ]
!&gt;     [ X11 | X12 ]   [ U1 |    ] [  0  0  0 |  0  0 -I ] [ V1 |    ]**H
!&gt; X = [-----------] = [---------] [---------------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | U2 ] [  0  0  0 |  I  0  0 ] [    | V2 ]
!&gt;                                 [  0  S  0 |  0  C  0 ]
!&gt;                                 [  0  0  I |  0  0  0 ]
!&gt;
!&gt; X11 is P-by-Q. The unitary matrices U1, U2, V1, and V2 are P-by-P,
!&gt; (M-P)-by-(M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. C and S are
!&gt; R-by-R nonnegative diagonal matrices satisfying C^2 + S^2 = I, in
!&gt; which R = MIN(P,M-P,Q,M-Q).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is computed;
!&gt;          otherwise:  U1 is not computed.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is computed;
!&gt;          otherwise:  U2 is not computed.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is computed;
!&gt;          otherwise:  V1T is not computed.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is computed;
!&gt;          otherwise:  V2T is not computed.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>SIGNS</i></p>

<pre>!&gt;          SIGNS is CHARACTER
!&gt;          = 'O':      The lower-left block is made nonpositive (the
!&gt;                       convention);
!&gt;          otherwise:  The upper-right block is made nonpositive (the
!&gt;                       convention).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in X11 and X12. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;= M.
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is COMPLEX array, dimension (LDX11,Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. LDX11 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is COMPLEX array, dimension (LDX12,M-Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. LDX12 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is COMPLEX array, dimension (LDX21,Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X11. LDX21 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is COMPLEX array, dimension (LDX22,M-Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X11. LDX22 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (R), in which R =
!&gt;          MIN(P,M-P,Q,M-Q).
!&gt;          C = DIAG( COS(THETA(1)), ... , COS(THETA(R)) ) and
!&gt;          S = DIAG( SIN(THETA(1)), ... , SIN(THETA(R)) ).
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is COMPLEX array, dimension (LDU1,P)
!&gt;          If JOBU1 = 'Y', U1 contains the P-by-P unitary matrix U1.
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of U1. If JOBU1 = 'Y', LDU1 &gt;=
!&gt;          MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is COMPLEX array, dimension (LDU2,M-P)
!&gt;          If JOBU2 = 'Y', U2 contains the (M-P)-by-(M-P) unitary
!&gt;          matrix U2.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of U2. If JOBU2 = 'Y', LDU2 &gt;=
!&gt;          MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is COMPLEX array, dimension (LDV1T,Q)
!&gt;          If JOBV1T = 'Y', V1T contains the Q-by-Q matrix unitary
!&gt;          matrix V1**H.
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of V1T. If JOBV1T = 'Y', LDV1T &gt;=
!&gt;          MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is COMPLEX array, dimension (LDV2T,M-Q)
!&gt;          If JOBV2T = 'Y', V2T contains the (M-Q)-by-(M-Q) unitary
!&gt;          matrix V2**H.
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of V2T. If JOBV2T = 'Y', LDV2T &gt;=
!&gt;          MAX(1,M-Q).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the work array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension MAX(1,LRWORK)
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt;          If INFO &gt; 0 on exit, RWORK(2:R) contains the values PHI(1),
!&gt;          ..., PHI(R-1) that, together with THETA(1), ..., THETA(R),
!&gt;          define the matrix in intermediate bidiagonal-block form
!&gt;          remaining after nonconvergence. INFO specifies the number
!&gt;          of nonzero PHI's.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the RWORK array, returns
!&gt;          this value as the first entry of the work array, and no error
!&gt;          message related to LRWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M-MIN(P,M-P,Q,M-Q))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  CBBCSD did not converge. See the description of RWORK
!&gt;                above for details.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>recursive subroutine dorcsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, character signs, integer m, integer p, integer q, double precision, dimension( ldx11, * ) x11, integer ldx11, double precision, dimension( ldx12, * ) x12, integer ldx12, double precision, dimension( ldx21, * ) x21, integer ldx21, double precision, dimension( ldx22, * ) x22, integer ldx22, double precision, dimension( * ) theta, double precision, dimension( ldu1, * ) u1, integer ldu1, double precision, dimension( ldu2, * ) u2, integer ldu2, double precision, dimension( ldv1t, * ) v1t, integer ldv1t, double precision, dimension( ldv2t, * ) v2t, integer ldv2t, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DORCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORCSD computes the CS decomposition of an M-by-M partitioned
!&gt; orthogonal matrix X:
!&gt;
!&gt;                                 [  I  0  0 |  0  0  0 ]
!&gt;                                 [  0  C  0 |  0 -S  0 ]
!&gt;     [ X11 | X12 ]   [ U1 |    ] [  0  0  0 |  0  0 -I ] [ V1 |    ]**T
!&gt; X = [-----------] = [---------] [---------------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | U2 ] [  0  0  0 |  I  0  0 ] [    | V2 ]
!&gt;                                 [  0  S  0 |  0  C  0 ]
!&gt;                                 [  0  0  I |  0  0  0 ]
!&gt;
!&gt; X11 is P-by-Q. The orthogonal matrices U1, U2, V1, and V2 are P-by-P,
!&gt; (M-P)-by-(M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. C and S are
!&gt; R-by-R nonnegative diagonal matrices satisfying C^2 + S^2 = I, in
!&gt; which R = MIN(P,M-P,Q,M-Q).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is computed;
!&gt;          otherwise:  U1 is not computed.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is computed;
!&gt;          otherwise:  U2 is not computed.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is computed;
!&gt;          otherwise:  V1T is not computed.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is computed;
!&gt;          otherwise:  V2T is not computed.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>SIGNS</i></p>

<pre>!&gt;          SIGNS is CHARACTER
!&gt;          = 'O':      The lower-left block is made nonpositive (the
!&gt;                       convention);
!&gt;          otherwise:  The upper-right block is made nonpositive (the
!&gt;                       convention).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in X11 and X12. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;= M.
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is DOUBLE PRECISION array, dimension (LDX11,Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. LDX11 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is DOUBLE PRECISION array, dimension (LDX12,M-Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. LDX12 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is DOUBLE PRECISION array, dimension (LDX21,Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X11. LDX21 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is DOUBLE PRECISION array, dimension (LDX22,M-Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X11. LDX22 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (R), in which R =
!&gt;          MIN(P,M-P,Q,M-Q).
!&gt;          C = DIAG( COS(THETA(1)), ... , COS(THETA(R)) ) and
!&gt;          S = DIAG( SIN(THETA(1)), ... , SIN(THETA(R)) ).
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is DOUBLE PRECISION array, dimension (LDU1,P)
!&gt;          If JOBU1 = 'Y', U1 contains the P-by-P orthogonal matrix U1.
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of U1. If JOBU1 = 'Y', LDU1 &gt;=
!&gt;          MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is DOUBLE PRECISION array, dimension (LDU2,M-P)
!&gt;          If JOBU2 = 'Y', U2 contains the (M-P)-by-(M-P) orthogonal
!&gt;          matrix U2.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of U2. If JOBU2 = 'Y', LDU2 &gt;=
!&gt;          MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is DOUBLE PRECISION array, dimension (LDV1T,Q)
!&gt;          If JOBV1T = 'Y', V1T contains the Q-by-Q matrix orthogonal
!&gt;          matrix V1**T.
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of V1T. If JOBV1T = 'Y', LDV1T &gt;=
!&gt;          MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is DOUBLE PRECISION array, dimension (LDV2T,M-Q)
!&gt;          If JOBV2T = 'Y', V2T contains the (M-Q)-by-(M-Q) orthogonal
!&gt;          matrix V2**T.
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of V2T. If JOBV2T = 'Y', LDV2T &gt;=
!&gt;          MAX(1,M-Q).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt;          If INFO &gt; 0 on exit, WORK(2:R) contains the values PHI(1),
!&gt;          ..., PHI(R-1) that, together with THETA(1), ..., THETA(R),
!&gt;          define the matrix in intermediate bidiagonal-block form
!&gt;          remaining after nonconvergence. INFO specifies the number
!&gt;          of nonzero PHI's.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the work array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M-MIN(P, M-P, Q, M-Q))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  DBBCSD did not converge. See the description of WORK
!&gt;                above for details.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>recursive subroutine sorcsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, character signs, integer m, integer p, integer q, real, dimension( ldx11, * ) x11, integer ldx11, real, dimension( ldx12, * ) x12, integer ldx12, real, dimension( ldx21, * ) x21, integer ldx21, real, dimension( ldx22, * ) x22, integer ldx22, real, dimension( * ) theta, real, dimension( ldu1, * ) u1, integer ldu1, real, dimension( ldu2, * ) u2, integer ldu2, real, dimension( ldv1t, * ) v1t, integer ldv1t, real, dimension( ldv2t, * ) v2t, integer ldv2t, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SORCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORCSD computes the CS decomposition of an M-by-M partitioned
!&gt; orthogonal matrix X:
!&gt;
!&gt;                                 [  I  0  0 |  0  0  0 ]
!&gt;                                 [  0  C  0 |  0 -S  0 ]
!&gt;     [ X11 | X12 ]   [ U1 |    ] [  0  0  0 |  0  0 -I ] [ V1 |    ]**T
!&gt; X = [-----------] = [---------] [---------------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | U2 ] [  0  0  0 |  I  0  0 ] [    | V2 ]
!&gt;                                 [  0  S  0 |  0  C  0 ]
!&gt;                                 [  0  0  I |  0  0  0 ]
!&gt;
!&gt; X11 is P-by-Q. The orthogonal matrices U1, U2, V1, and V2 are P-by-P,
!&gt; (M-P)-by-(M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. C and S are
!&gt; R-by-R nonnegative diagonal matrices satisfying C^2 + S^2 = I, in
!&gt; which R = MIN(P,M-P,Q,M-Q).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is computed;
!&gt;          otherwise:  U1 is not computed.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is computed;
!&gt;          otherwise:  U2 is not computed.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is computed;
!&gt;          otherwise:  V1T is not computed.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is computed;
!&gt;          otherwise:  V2T is not computed.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>SIGNS</i></p>

<pre>!&gt;          SIGNS is CHARACTER
!&gt;          = 'O':      The lower-left block is made nonpositive (the
!&gt;                       convention);
!&gt;          otherwise:  The upper-right block is made nonpositive (the
!&gt;                       convention).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in X11 and X12. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;= M.
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is REAL array, dimension (LDX11,Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. LDX11 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is REAL array, dimension (LDX12,M-Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. LDX12 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is REAL array, dimension (LDX21,Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X11. LDX21 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is REAL array, dimension (LDX22,M-Q)
!&gt;          On entry, part of the orthogonal matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X11. LDX22 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (R), in which R =
!&gt;          MIN(P,M-P,Q,M-Q).
!&gt;          C = DIAG( COS(THETA(1)), ... , COS(THETA(R)) ) and
!&gt;          S = DIAG( SIN(THETA(1)), ... , SIN(THETA(R)) ).
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is REAL array, dimension (LDU1,P)
!&gt;          If JOBU1 = 'Y', U1 contains the P-by-P orthogonal matrix U1.
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of U1. If JOBU1 = 'Y', LDU1 &gt;=
!&gt;          MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is REAL array, dimension (LDU2,M-P)
!&gt;          If JOBU2 = 'Y', U2 contains the (M-P)-by-(M-P) orthogonal
!&gt;          matrix U2.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of U2. If JOBU2 = 'Y', LDU2 &gt;=
!&gt;          MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is REAL array, dimension (LDV1T,Q)
!&gt;          If JOBV1T = 'Y', V1T contains the Q-by-Q matrix orthogonal
!&gt;          matrix V1**T.
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of V1T. If JOBV1T = 'Y', LDV1T &gt;=
!&gt;          MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is REAL array, dimension (LDV2T,M-Q)
!&gt;          If JOBV2T = 'Y', V2T contains the (M-Q)-by-(M-Q) orthogonal
!&gt;          matrix V2**T.
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of V2T. If JOBV2T = 'Y', LDV2T &gt;=
!&gt;          MAX(1,M-Q).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt;          If INFO &gt; 0 on exit, WORK(2:R) contains the values PHI(1),
!&gt;          ..., PHI(R-1) that, together with THETA(1), ..., THETA(R),
!&gt;          define the matrix in intermediate bidiagonal-block form
!&gt;          remaining after nonconvergence. INFO specifies the number
!&gt;          of nonzero PHI's.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the work array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M-MIN(P, M-P, Q, M-Q))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  SBBCSD did not converge. See the description of WORK
!&gt;                above for details.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>recursive subroutine zuncsd (character jobu1, character jobu2, character jobv1t, character jobv2t, character trans, character signs, integer m, integer p, integer q, complex*16, dimension( ldx11, * ) x11, integer ldx11, complex*16, dimension( ldx12, * ) x12, integer ldx12, complex*16, dimension( ldx21, * ) x21, integer ldx21, complex*16, dimension( ldx22, * ) x22, integer ldx22, double precision, dimension( * ) theta, complex*16, dimension( ldu1, * ) u1, integer ldu1, complex*16, dimension( ldu2, * ) u2, integer ldu2, complex*16, dimension( ldv1t, * ) v1t, integer ldv1t, complex*16, dimension( ldv2t, * ) v2t, integer ldv2t, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer lrwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZUNCSD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNCSD computes the CS decomposition of an M-by-M partitioned
!&gt; unitary matrix X:
!&gt;
!&gt;                                 [  I  0  0 |  0  0  0 ]
!&gt;                                 [  0  C  0 |  0 -S  0 ]
!&gt;     [ X11 | X12 ]   [ U1 |    ] [  0  0  0 |  0  0 -I ] [ V1 |    ]**H
!&gt; X = [-----------] = [---------] [---------------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | U2 ] [  0  0  0 |  I  0  0 ] [    | V2 ]
!&gt;                                 [  0  S  0 |  0  C  0 ]
!&gt;                                 [  0  0  I |  0  0  0 ]
!&gt;
!&gt; X11 is P-by-Q. The unitary matrices U1, U2, V1, and V2 are P-by-P,
!&gt; (M-P)-by-(M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. C and S are
!&gt; R-by-R nonnegative diagonal matrices satisfying C^2 + S^2 = I, in
!&gt; which R = MIN(P,M-P,Q,M-Q).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBU1</i></p>
<pre>!&gt;          JOBU1 is CHARACTER
!&gt;          = 'Y':      U1 is computed;
!&gt;          otherwise:  U1 is not computed.
!&gt; </pre>
<p><i>JOBU2</i></p>

<pre>!&gt;          JOBU2 is CHARACTER
!&gt;          = 'Y':      U2 is computed;
!&gt;          otherwise:  U2 is not computed.
!&gt; </pre>
<p><i>JOBV1T</i></p>

<pre>!&gt;          JOBV1T is CHARACTER
!&gt;          = 'Y':      V1T is computed;
!&gt;          otherwise:  V1T is not computed.
!&gt; </pre>
<p><i>JOBV2T</i></p>

<pre>!&gt;          JOBV2T is CHARACTER
!&gt;          = 'Y':      V2T is computed;
!&gt;          otherwise:  V2T is not computed.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER
!&gt;          = 'T':      X, U1, U2, V1T, and V2T are stored in row-major
!&gt;                      order;
!&gt;          otherwise:  X, U1, U2, V1T, and V2T are stored in column-
!&gt;                      major order.
!&gt; </pre>
<p><i>SIGNS</i></p>

<pre>!&gt;          SIGNS is CHARACTER
!&gt;          = 'O':      The lower-left block is made nonpositive (the
!&gt;                       convention);
!&gt;          otherwise:  The upper-right block is made nonpositive (the
!&gt;                       convention).
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows and columns in X.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;          The number of rows in X11 and X12. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;= M.
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is COMPLEX*16 array, dimension (LDX11,Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. LDX11 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is COMPLEX*16 array, dimension (LDX12,M-Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. LDX12 &gt;= MAX(1,P).
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is COMPLEX*16 array, dimension (LDX21,Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X11. LDX21 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is COMPLEX*16 array, dimension (LDX22,M-Q)
!&gt;          On entry, part of the unitary matrix whose CSD is desired.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X11. LDX22 &gt;= MAX(1,M-P).
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (R), in which R =
!&gt;          MIN(P,M-P,Q,M-Q).
!&gt;          C = DIAG( COS(THETA(1)), ... , COS(THETA(R)) ) and
!&gt;          S = DIAG( SIN(THETA(1)), ... , SIN(THETA(R)) ).
!&gt; </pre>
<p><i>U1</i></p>

<pre>!&gt;          U1 is COMPLEX*16 array, dimension (LDU1,P)
!&gt;          If JOBU1 = 'Y', U1 contains the P-by-P unitary matrix U1.
!&gt; </pre>
<p><i>LDU1</i></p>

<pre>!&gt;          LDU1 is INTEGER
!&gt;          The leading dimension of U1. If JOBU1 = 'Y', LDU1 &gt;=
!&gt;          MAX(1,P).
!&gt; </pre>
<p><i>U2</i></p>

<pre>!&gt;          U2 is COMPLEX*16 array, dimension (LDU2,M-P)
!&gt;          If JOBU2 = 'Y', U2 contains the (M-P)-by-(M-P) unitary
!&gt;          matrix U2.
!&gt; </pre>
<p><i>LDU2</i></p>

<pre>!&gt;          LDU2 is INTEGER
!&gt;          The leading dimension of U2. If JOBU2 = 'Y', LDU2 &gt;=
!&gt;          MAX(1,M-P).
!&gt; </pre>
<p><i>V1T</i></p>

<pre>!&gt;          V1T is COMPLEX*16 array, dimension (LDV1T,Q)
!&gt;          If JOBV1T = 'Y', V1T contains the Q-by-Q matrix unitary
!&gt;          matrix V1**H.
!&gt; </pre>
<p><i>LDV1T</i></p>

<pre>!&gt;          LDV1T is INTEGER
!&gt;          The leading dimension of V1T. If JOBV1T = 'Y', LDV1T &gt;=
!&gt;          MAX(1,Q).
!&gt; </pre>
<p><i>V2T</i></p>

<pre>!&gt;          V2T is COMPLEX*16 array, dimension (LDV2T,M-Q)
!&gt;          If JOBV2T = 'Y', V2T contains the (M-Q)-by-(M-Q) unitary
!&gt;          matrix V2**H.
!&gt; </pre>
<p><i>LDV2T</i></p>

<pre>!&gt;          LDV2T is INTEGER
!&gt;          The leading dimension of V2T. If JOBV2T = 'Y', LDV2T &gt;=
!&gt;          MAX(1,M-Q).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the work array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension MAX(1,LRWORK)
!&gt;          On exit, if INFO = 0, RWORK(1) returns the optimal LRWORK.
!&gt;          If INFO &gt; 0 on exit, RWORK(2:R) contains the values PHI(1),
!&gt;          ..., PHI(R-1) that, together with THETA(1), ..., THETA(R),
!&gt;          define the matrix in intermediate bidiagonal-block form
!&gt;          remaining after nonconvergence. INFO specifies the number
!&gt;          of nonzero PHI's.
!&gt; </pre>
<p><i>LRWORK</i></p>

<pre>!&gt;          LRWORK is INTEGER
!&gt;          The dimension of the array RWORK.
!&gt;
!&gt;          If LRWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the RWORK array, returns
!&gt;          this value as the first entry of the work array, and no error
!&gt;          message related to LRWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (M-MIN(P,M-P,Q,M-Q))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  ZBBCSD did not converge. See the description of RWORK
!&gt;                above for details.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p>
<p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
