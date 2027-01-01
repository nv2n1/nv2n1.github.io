---
title: "unbdb(3)"
name: "unbdb"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unbdb/"
description: "unbdb – {un,or}bdb: bidiagonalize partitioned unitary matrix, step in uncsd"
---

<p>unbdb – {un,or}bdb: bidiagonalize partitioned unitary matrix, step in uncsd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunbdb (trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, phi, taup1, taup2, tauq1, tauq2, work, lwork, info) CUNBDB subroutine dorbdb (trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, phi, taup1, taup2, tauq1, tauq2, work, lwork, info) DORBDB subroutine sorbdb (trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, phi, taup1, taup2, tauq1, tauq2, work, lwork, info) SORBDB subroutine zunbdb (trans, signs, m, p, q, x11, ldx11, x12, ldx12, x21, ldx21, x22, ldx22, theta, phi, taup1, taup2, tauq1, tauq2, work, lwork, info) ZUNBDB</p> <h2>Function Documentation</h2> <h3>subroutine cunbdb (character trans, character signs, integer m, integer p, integer q, complex, dimension( ldx11, * ) x11, integer ldx11, complex, dimension( ldx12, * ) x12, integer ldx12, complex, dimension( ldx21, * ) x21, integer ldx21, complex, dimension( ldx22, * ) x22, integer ldx22, real, dimension( * ) theta, real, dimension( * ) phi, complex, dimension( * ) taup1, complex, dimension( * ) taup2, complex, dimension( * ) tauq1, complex, dimension( * ) tauq2, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNBDB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNBDB simultaneously bidiagonalizes the blocks of an M-by-M
!&gt; partitioned unitary matrix X:
!&gt;
!&gt;                                 [ B11 | B12 0  0 ]
!&gt;     [ X11 | X12 ]   [ P1 |    ] [  0  |  0 -I  0 ] [ Q1 |    ]**H
!&gt; X = [-----------] = [---------] [----------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | P2 ] [ B21 | B22 0  0 ] [    | Q2 ]
!&gt;                                 [  0  |  0  0  I ]
!&gt;
!&gt; X11 is P-by-Q. Q must be no larger than P, M-P, or M-Q. (If this is
!&gt; not the case, then X must be transposed and/or permuted. This can be
!&gt; done in constant time using the TRANS and SIGNS options. See CUNCSD
!&gt; for details.)
!&gt;
!&gt; The unitary matrices P1, P2, Q1, and Q2 are P-by-P, (M-P)-by-
!&gt; (M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. They are
!&gt; represented implicitly by Householder vectors.
!&gt;
!&gt; B11, B12, B21, and B22 are Q-by-Q bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt; </pre> <p><b>Parameters</b></p>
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
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;=
!&gt;          MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is COMPLEX array, dimension (LDX11,Q)
!&gt;          On entry, the top-left block of the unitary matrix to be
!&gt;          reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X11) specify reflectors for P1,
!&gt;             the rows of triu(X11,1) specify reflectors for Q1;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X11) specify reflectors for P1,
!&gt;             the columns of tril(X11,-1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. If TRANS = 'N', then LDX11 &gt;=
!&gt;          P; else LDX11 &gt;= Q.
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is COMPLEX array, dimension (LDX12,M-Q)
!&gt;          On entry, the top-right block of the unitary matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X12) specify the first P reflectors for
!&gt;             Q2;
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X12) specify the first P reflectors
!&gt;             for Q2.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. If TRANS = 'N', then LDX12 &gt;=
!&gt;          P; else LDX11 &gt;= M-Q.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is COMPLEX array, dimension (LDX21,Q)
!&gt;          On entry, the bottom-left block of the unitary matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X21) specify reflectors for P2;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X21. If TRANS = 'N', then LDX21 &gt;=
!&gt;          M-P; else LDX21 &gt;= Q.
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is COMPLEX array, dimension (LDX22,M-Q)
!&gt;          On entry, the bottom-right block of the unitary matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X22(Q+1:M-P,P+1:M-Q)) specify the last
!&gt;             M-P-Q reflectors for Q2,
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X22(P+1:M-Q,Q+1:M-P)) specify the last
!&gt;             M-P-Q reflectors for P2.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X22. If TRANS = 'N', then LDX22 &gt;=
!&gt;          M-P; else LDX22 &gt;= M-Q.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (Q)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is REAL array, dimension (Q-1)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is COMPLEX array, dimension (P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is COMPLEX array, dimension (M-P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is COMPLEX array, dimension (Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q1.
!&gt; </pre>
<p><i>TAUQ2</i></p>

<pre>!&gt;          TAUQ2 is COMPLEX array, dimension (M-Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The bidiagonal blocks B11, B12, B21, and B22 are represented
!&gt;  implicitly by angles THETA(1), ..., THETA(Q) and PHI(1), ...,
!&gt;  PHI(Q-1). B11 and B21 are upper bidiagonal, while B21 and B22 are
!&gt;  lower bidiagonal. Every entry in each bidiagonal band is a product
!&gt;  of a sine or cosine of a THETA with a sine or cosine of a PHI. See
!&gt;  [1] or CUNCSD for details.
!&gt;
!&gt;  P1, P2, Q1, and Q2 are represented as products of elementary
!&gt;  reflectors. See CUNCSD for details on generating P1, P2, Q1, and Q2
!&gt;  using CUNGQR and CUNGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h3>subroutine dorbdb (character trans, character signs, integer m, integer p, integer q, double precision, dimension( ldx11, * ) x11, integer ldx11, double precision, dimension( ldx12, * ) x12, integer ldx12, double precision, dimension( ldx21, * ) x21, integer ldx21, double precision, dimension( ldx22, * ) x22, integer ldx22, double precision, dimension( * ) theta, double precision, dimension( * ) phi, double precision, dimension( * ) taup1, double precision, dimension( * ) taup2, double precision, dimension( * ) tauq1, double precision, dimension( * ) tauq2, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORBDB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORBDB simultaneously bidiagonalizes the blocks of an M-by-M
!&gt; partitioned orthogonal matrix X:
!&gt;
!&gt;                                 [ B11 | B12 0  0 ]
!&gt;     [ X11 | X12 ]   [ P1 |    ] [  0  |  0 -I  0 ] [ Q1 |    ]**T
!&gt; X = [-----------] = [---------] [----------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | P2 ] [ B21 | B22 0  0 ] [    | Q2 ]
!&gt;                                 [  0  |  0  0  I ]
!&gt;
!&gt; X11 is P-by-Q. Q must be no larger than P, M-P, or M-Q. (If this is
!&gt; not the case, then X must be transposed and/or permuted. This can be
!&gt; done in constant time using the TRANS and SIGNS options. See DORCSD
!&gt; for details.)
!&gt;
!&gt; The orthogonal matrices P1, P2, Q1, and Q2 are P-by-P, (M-P)-by-
!&gt; (M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. They are
!&gt; represented implicitly by Householder vectors.
!&gt;
!&gt; B11, B12, B21, and B22 are Q-by-Q bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt; </pre> <p><b>Parameters</b></p>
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
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;=
!&gt;          MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is DOUBLE PRECISION array, dimension (LDX11,Q)
!&gt;          On entry, the top-left block of the orthogonal matrix to be
!&gt;          reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X11) specify reflectors for P1,
!&gt;             the rows of triu(X11,1) specify reflectors for Q1;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X11) specify reflectors for P1,
!&gt;             the columns of tril(X11,-1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. If TRANS = 'N', then LDX11 &gt;=
!&gt;          P; else LDX11 &gt;= Q.
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is DOUBLE PRECISION array, dimension (LDX12,M-Q)
!&gt;          On entry, the top-right block of the orthogonal matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X12) specify the first P reflectors for
!&gt;             Q2;
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X12) specify the first P reflectors
!&gt;             for Q2.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. If TRANS = 'N', then LDX12 &gt;=
!&gt;          P; else LDX11 &gt;= M-Q.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is DOUBLE PRECISION array, dimension (LDX21,Q)
!&gt;          On entry, the bottom-left block of the orthogonal matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X21) specify reflectors for P2;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X21. If TRANS = 'N', then LDX21 &gt;=
!&gt;          M-P; else LDX21 &gt;= Q.
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is DOUBLE PRECISION array, dimension (LDX22,M-Q)
!&gt;          On entry, the bottom-right block of the orthogonal matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X22(Q+1:M-P,P+1:M-Q)) specify the last
!&gt;             M-P-Q reflectors for Q2,
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X22(P+1:M-Q,Q+1:M-P)) specify the last
!&gt;             M-P-Q reflectors for P2.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X22. If TRANS = 'N', then LDX22 &gt;=
!&gt;          M-P; else LDX22 &gt;= M-Q.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (Q)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is DOUBLE PRECISION array, dimension (P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is DOUBLE PRECISION array, dimension (M-P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is DOUBLE PRECISION array, dimension (Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q1.
!&gt; </pre>
<p><i>TAUQ2</i></p>

<pre>!&gt;          TAUQ2 is DOUBLE PRECISION array, dimension (M-Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The bidiagonal blocks B11, B12, B21, and B22 are represented
!&gt;  implicitly by angles THETA(1), ..., THETA(Q) and PHI(1), ...,
!&gt;  PHI(Q-1). B11 and B21 are upper bidiagonal, while B21 and B22 are
!&gt;  lower bidiagonal. Every entry in each bidiagonal band is a product
!&gt;  of a sine or cosine of a THETA with a sine or cosine of a PHI. See
!&gt;  [1] or DORCSD for details.
!&gt;
!&gt;  P1, P2, Q1, and Q2 are represented as products of elementary
!&gt;  reflectors. See DORCSD for details on generating P1, P2, Q1, and Q2
!&gt;  using DORGQR and DORGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h3>subroutine sorbdb (character trans, character signs, integer m, integer p, integer q, real, dimension( ldx11, * ) x11, integer ldx11, real, dimension( ldx12, * ) x12, integer ldx12, real, dimension( ldx21, * ) x21, integer ldx21, real, dimension( ldx22, * ) x22, integer ldx22, real, dimension( * ) theta, real, dimension( * ) phi, real, dimension( * ) taup1, real, dimension( * ) taup2, real, dimension( * ) tauq1, real, dimension( * ) tauq2, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORBDB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORBDB simultaneously bidiagonalizes the blocks of an M-by-M
!&gt; partitioned orthogonal matrix X:
!&gt;
!&gt;                                 [ B11 | B12 0  0 ]
!&gt;     [ X11 | X12 ]   [ P1 |    ] [  0  |  0 -I  0 ] [ Q1 |    ]**T
!&gt; X = [-----------] = [---------] [----------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | P2 ] [ B21 | B22 0  0 ] [    | Q2 ]
!&gt;                                 [  0  |  0  0  I ]
!&gt;
!&gt; X11 is P-by-Q. Q must be no larger than P, M-P, or M-Q. (If this is
!&gt; not the case, then X must be transposed and/or permuted. This can be
!&gt; done in constant time using the TRANS and SIGNS options. See SORCSD
!&gt; for details.)
!&gt;
!&gt; The orthogonal matrices P1, P2, Q1, and Q2 are P-by-P, (M-P)-by-
!&gt; (M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. They are
!&gt; represented implicitly by Householder vectors.
!&gt;
!&gt; B11, B12, B21, and B22 are Q-by-Q bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt; </pre> <p><b>Parameters</b></p>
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
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;=
!&gt;          MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is REAL array, dimension (LDX11,Q)
!&gt;          On entry, the top-left block of the orthogonal matrix to be
!&gt;          reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X11) specify reflectors for P1,
!&gt;             the rows of triu(X11,1) specify reflectors for Q1;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X11) specify reflectors for P1,
!&gt;             the columns of tril(X11,-1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. If TRANS = 'N', then LDX11 &gt;=
!&gt;          P; else LDX11 &gt;= Q.
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is REAL array, dimension (LDX12,M-Q)
!&gt;          On entry, the top-right block of the orthogonal matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X12) specify the first P reflectors for
!&gt;             Q2;
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X12) specify the first P reflectors
!&gt;             for Q2.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. If TRANS = 'N', then LDX12 &gt;=
!&gt;          P; else LDX11 &gt;= M-Q.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is REAL array, dimension (LDX21,Q)
!&gt;          On entry, the bottom-left block of the orthogonal matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X21) specify reflectors for P2;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X21. If TRANS = 'N', then LDX21 &gt;=
!&gt;          M-P; else LDX21 &gt;= Q.
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is REAL array, dimension (LDX22,M-Q)
!&gt;          On entry, the bottom-right block of the orthogonal matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X22(Q+1:M-P,P+1:M-Q)) specify the last
!&gt;             M-P-Q reflectors for Q2,
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X22(P+1:M-Q,Q+1:M-P)) specify the last
!&gt;             M-P-Q reflectors for P2.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X22. If TRANS = 'N', then LDX22 &gt;=
!&gt;          M-P; else LDX22 &gt;= M-Q.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (Q)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is REAL array, dimension (Q-1)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is REAL array, dimension (P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is REAL array, dimension (M-P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is REAL array, dimension (Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q1.
!&gt; </pre>
<p><i>TAUQ2</i></p>

<pre>!&gt;          TAUQ2 is REAL array, dimension (M-Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The bidiagonal blocks B11, B12, B21, and B22 are represented
!&gt;  implicitly by angles THETA(1), ..., THETA(Q) and PHI(1), ...,
!&gt;  PHI(Q-1). B11 and B21 are upper bidiagonal, while B21 and B22 are
!&gt;  lower bidiagonal. Every entry in each bidiagonal band is a product
!&gt;  of a sine or cosine of a THETA with a sine or cosine of a PHI. See
!&gt;  [1] or SORCSD for details.
!&gt;
!&gt;  P1, P2, Q1, and Q2 are represented as products of elementary
!&gt;  reflectors. See SORCSD for details on generating P1, P2, Q1, and Q2
!&gt;  using SORGQR and SORGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h3>subroutine zunbdb (character trans, character signs, integer m, integer p, integer q, complex*16, dimension( ldx11, * ) x11, integer ldx11, complex*16, dimension( ldx12, * ) x12, integer ldx12, complex*16, dimension( ldx21, * ) x21, integer ldx21, complex*16, dimension( ldx22, * ) x22, integer ldx22, double precision, dimension( * ) theta, double precision, dimension( * ) phi, complex*16, dimension( * ) taup1, complex*16, dimension( * ) taup2, complex*16, dimension( * ) tauq1, complex*16, dimension( * ) tauq2, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNBDB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNBDB simultaneously bidiagonalizes the blocks of an M-by-M
!&gt; partitioned unitary matrix X:
!&gt;
!&gt;                                 [ B11 | B12 0  0 ]
!&gt;     [ X11 | X12 ]   [ P1 |    ] [  0  |  0 -I  0 ] [ Q1 |    ]**H
!&gt; X = [-----------] = [---------] [----------------] [---------]   .
!&gt;     [ X21 | X22 ]   [    | P2 ] [ B21 | B22 0  0 ] [    | Q2 ]
!&gt;                                 [  0  |  0  0  I ]
!&gt;
!&gt; X11 is P-by-Q. Q must be no larger than P, M-P, or M-Q. (If this is
!&gt; not the case, then X must be transposed and/or permuted. This can be
!&gt; done in constant time using the TRANS and SIGNS options. See ZUNCSD
!&gt; for details.)
!&gt;
!&gt; The unitary matrices P1, P2, Q1, and Q2 are P-by-P, (M-P)-by-
!&gt; (M-P), Q-by-Q, and (M-Q)-by-(M-Q), respectively. They are
!&gt; represented implicitly by Householder vectors.
!&gt;
!&gt; B11, B12, B21, and B22 are Q-by-Q bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt; </pre> <p><b>Parameters</b></p>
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
!&gt;          The number of columns in X11 and X21. 0 &lt;= Q &lt;=
!&gt;          MIN(P,M-P,M-Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is COMPLEX*16 array, dimension (LDX11,Q)
!&gt;          On entry, the top-left block of the unitary matrix to be
!&gt;          reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X11) specify reflectors for P1,
!&gt;             the rows of triu(X11,1) specify reflectors for Q1;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X11) specify reflectors for P1,
!&gt;             the columns of tril(X11,-1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;          The leading dimension of X11. If TRANS = 'N', then LDX11 &gt;=
!&gt;          P; else LDX11 &gt;= Q.
!&gt; </pre>
<p><i>X12</i></p>

<pre>!&gt;          X12 is COMPLEX*16 array, dimension (LDX12,M-Q)
!&gt;          On entry, the top-right block of the unitary matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X12) specify the first P reflectors for
!&gt;             Q2;
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X12) specify the first P reflectors
!&gt;             for Q2.
!&gt; </pre>
<p><i>LDX12</i></p>

<pre>!&gt;          LDX12 is INTEGER
!&gt;          The leading dimension of X12. If TRANS = 'N', then LDX12 &gt;=
!&gt;          P; else LDX11 &gt;= M-Q.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is COMPLEX*16 array, dimension (LDX21,Q)
!&gt;          On entry, the bottom-left block of the unitary matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the columns of tril(X21) specify reflectors for P2;
!&gt;          else TRANS = 'T', and
!&gt;             the rows of triu(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;          The leading dimension of X21. If TRANS = 'N', then LDX21 &gt;=
!&gt;          M-P; else LDX21 &gt;= Q.
!&gt; </pre>
<p><i>X22</i></p>

<pre>!&gt;          X22 is COMPLEX*16 array, dimension (LDX22,M-Q)
!&gt;          On entry, the bottom-right block of the unitary matrix to
!&gt;          be reduced. On exit, the form depends on TRANS:
!&gt;          If TRANS = 'N', then
!&gt;             the rows of triu(X22(Q+1:M-P,P+1:M-Q)) specify the last
!&gt;             M-P-Q reflectors for Q2,
!&gt;          else TRANS = 'T', and
!&gt;             the columns of tril(X22(P+1:M-Q,Q+1:M-P)) specify the last
!&gt;             M-P-Q reflectors for P2.
!&gt; </pre>
<p><i>LDX22</i></p>

<pre>!&gt;          LDX22 is INTEGER
!&gt;          The leading dimension of X22. If TRANS = 'N', then LDX22 &gt;=
!&gt;          M-P; else LDX22 &gt;= M-Q.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (Q)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is DOUBLE PRECISION array, dimension (Q-1)
!&gt;          The entries of the bidiagonal blocks B11, B12, B21, B22 can
!&gt;          be computed from the angles THETA and PHI. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is COMPLEX*16 array, dimension (P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is COMPLEX*16 array, dimension (M-P)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is COMPLEX*16 array, dimension (Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q1.
!&gt; </pre>
<p><i>TAUQ2</i></p>

<pre>!&gt;          TAUQ2 is COMPLEX*16 array, dimension (M-Q)
!&gt;          The scalar factors of the elementary reflectors that define
!&gt;          Q2.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The bidiagonal blocks B11, B12, B21, and B22 are represented
!&gt;  implicitly by angles THETA(1), ..., THETA(Q) and PHI(1), ...,
!&gt;  PHI(Q-1). B11 and B21 are upper bidiagonal, while B21 and B22 are
!&gt;  lower bidiagonal. Every entry in each bidiagonal band is a product
!&gt;  of a sine or cosine of a THETA with a sine or cosine of a PHI. See
!&gt;  [1] or ZUNCSD for details.
!&gt;
!&gt;  P1, P2, Q1, and Q2 are represented as products of elementary
!&gt;  reflectors. See ZUNCSD for details on generating P1, P2, Q1, and Q2
!&gt;  using ZUNGQR and ZUNGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
