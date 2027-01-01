---
title: "unbdb4(3)"
name: "unbdb4"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unbdb4/"
description: "unbdb4 – {un,or}bdb4: step in uncsd2by1"
---

<p>unbdb4 – {un,or}bdb4: step in uncsd2by1</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunbdb4 (m, p, q, x11, ldx11, x21, ldx21, theta, phi, taup1, taup2, tauq1, phantom, work, lwork, info) CUNBDB4 subroutine dorbdb4 (m, p, q, x11, ldx11, x21, ldx21, theta, phi, taup1, taup2, tauq1, phantom, work, lwork, info) DORBDB4 subroutine sorbdb4 (m, p, q, x11, ldx11, x21, ldx21, theta, phi, taup1, taup2, tauq1, phantom, work, lwork, info) SORBDB4 subroutine zunbdb4 (m, p, q, x11, ldx11, x21, ldx21, theta, phi, taup1, taup2, tauq1, phantom, work, lwork, info) ZUNBDB4</p> <h2>Function Documentation</h2> <h3>subroutine cunbdb4 (integer m, integer p, integer q, complex, dimension(ldx11,*) x11, integer ldx11, complex, dimension(ldx21,*) x21, integer ldx21, real, dimension(*) theta, real, dimension(*) phi, complex, dimension(*) taup1, complex, dimension(*) taup2, complex, dimension(*) tauq1, complex, dimension(*) phantom, complex, dimension(*) work, integer lwork, integer info)</h3>
<p><b>CUNBDB4</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNBDB4 simultaneously bidiagonalizes the blocks of a tall and skinny
!&gt; matrix X with orthonormal columns:
!&gt;
!&gt;                            [ B11 ]
!&gt;      [ X11 ]   [ P1 |    ] [  0  ]
!&gt;      [-----] = [---------] [-----] Q1**T .
!&gt;      [ X21 ]   [    | P2 ] [ B21 ]
!&gt;                            [  0  ]
!&gt;
!&gt; X11 is P-by-Q, and X21 is (M-P)-by-Q. M-Q must be no larger than P,
!&gt; M-P, or Q. Routines CUNBDB1, CUNBDB2, and CUNBDB3 handle cases in
!&gt; which M-Q is not the minimum dimension.
!&gt;
!&gt; The unitary matrices P1, P2, and Q1 are P-by-P, (M-P)-by-(M-P),
!&gt; and (M-Q)-by-(M-Q), respectively. They are represented implicitly by
!&gt; Householder vectors.
!&gt;
!&gt; B11 and B12 are (M-Q)-by-(M-Q) bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           The number of rows X11 plus the number of rows in X21.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;           The number of rows in X11. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;           The number of columns in X11 and X21. 0 &lt;= Q &lt;= M and
!&gt;           M-Q &lt;= min(P,M-P,Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is COMPLEX array, dimension (LDX11,Q)
!&gt;           On entry, the top block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X11) specify reflectors for P1 and
!&gt;           the rows of triu(X11,1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;           The leading dimension of X11. LDX11 &gt;= P.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is COMPLEX array, dimension (LDX21,Q)
!&gt;           On entry, the bottom block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;           The leading dimension of X21. LDX21 &gt;= M-P.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (Q)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is REAL array, dimension (Q-1)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is COMPLEX array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is COMPLEX array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is COMPLEX array, dimension (Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           Q1.
!&gt; </pre>
<p><i>PHANTOM</i></p>

<pre>!&gt;          PHANTOM is COMPLEX array, dimension (M)
!&gt;           The routine computes an M-by-1 column vector Y that is
!&gt;           orthogonal to the columns of [ X11; X21 ]. PHANTOM(1:P) and
!&gt;           PHANTOM(P+1:M) contain Householder vectors for Y(1:P) and
!&gt;           Y(P+1:M), respectively.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;           If LWORK = -1, then a workspace query is assumed; the routine
!&gt;           only calculates the optimal size of the WORK array, returns
!&gt;           this value as the first entry of the WORK array, and no error
!&gt;           message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The upper-bidiagonal blocks B11, B21 are represented implicitly by
!&gt;  angles THETA(1), ..., THETA(Q) and PHI(1), ..., PHI(Q-1). Every entry
!&gt;  in each bidiagonal band is a product of a sine or cosine of a THETA
!&gt;  with a sine or cosine of a PHI. See [1] or CUNCSD for details.
!&gt;
!&gt;  P1, P2, and Q1 are represented as products of elementary reflectors.
!&gt;  See CUNCSD2BY1 for details on generating P1, P2, and Q1 using CUNGQR
!&gt;  and CUNGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h3>subroutine dorbdb4 (integer m, integer p, integer q, double precision, dimension(ldx11,*) x11, integer ldx11, double precision, dimension(ldx21,*) x21, integer ldx21, double precision, dimension(*) theta, double precision, dimension(*) phi, double precision, dimension(*) taup1, double precision, dimension(*) taup2, double precision, dimension(*) tauq1, double precision, dimension(*) phantom, double precision, dimension(*) work, integer lwork, integer info)</h3>
<p><b>DORBDB4</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORBDB4 simultaneously bidiagonalizes the blocks of a tall and skinny
!&gt; matrix X with orthonormal columns:
!&gt;
!&gt;                            [ B11 ]
!&gt;      [ X11 ]   [ P1 |    ] [  0  ]
!&gt;      [-----] = [---------] [-----] Q1**T .
!&gt;      [ X21 ]   [    | P2 ] [ B21 ]
!&gt;                            [  0  ]
!&gt;
!&gt; X11 is P-by-Q, and X21 is (M-P)-by-Q. M-Q must be no larger than P,
!&gt; M-P, or Q. Routines DORBDB1, DORBDB2, and DORBDB3 handle cases in
!&gt; which M-Q is not the minimum dimension.
!&gt;
!&gt; The orthogonal matrices P1, P2, and Q1 are P-by-P, (M-P)-by-(M-P),
!&gt; and (M-Q)-by-(M-Q), respectively. They are represented implicitly by
!&gt; Householder vectors.
!&gt;
!&gt; B11 and B12 are (M-Q)-by-(M-Q) bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           The number of rows X11 plus the number of rows in X21.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;           The number of rows in X11. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;           The number of columns in X11 and X21. 0 &lt;= Q &lt;= M and
!&gt;           M-Q &lt;= min(P,M-P,Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is DOUBLE PRECISION array, dimension (LDX11,Q)
!&gt;           On entry, the top block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X11) specify reflectors for P1 and
!&gt;           the rows of triu(X11,1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;           The leading dimension of X11. LDX11 &gt;= P.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is DOUBLE PRECISION array, dimension (LDX21,Q)
!&gt;           On entry, the bottom block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;           The leading dimension of X21. LDX21 &gt;= M-P.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (Q)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is DOUBLE PRECISION array, dimension (Q-1)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is DOUBLE PRECISION array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is DOUBLE PRECISION array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is DOUBLE PRECISION array, dimension (Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           Q1.
!&gt; </pre>
<p><i>PHANTOM</i></p>

<pre>!&gt;          PHANTOM is DOUBLE PRECISION array, dimension (M)
!&gt;           The routine computes an M-by-1 column vector Y that is
!&gt;           orthogonal to the columns of [ X11; X21 ]. PHANTOM(1:P) and
!&gt;           PHANTOM(P+1:M) contain Householder vectors for Y(1:P) and
!&gt;           Y(P+1:M), respectively.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;           If LWORK = -1, then a workspace query is assumed; the routine
!&gt;           only calculates the optimal size of the WORK array, returns
!&gt;           this value as the first entry of the WORK array, and no error
!&gt;           message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The upper-bidiagonal blocks B11, B21 are represented implicitly by
!&gt;  angles THETA(1), ..., THETA(Q) and PHI(1), ..., PHI(Q-1). Every entry
!&gt;  in each bidiagonal band is a product of a sine or cosine of a THETA
!&gt;  with a sine or cosine of a PHI. See [1] or DORCSD for details.
!&gt;
!&gt;  P1, P2, and Q1 are represented as products of elementary reflectors.
!&gt;  See DORCSD2BY1 for details on generating P1, P2, and Q1 using DORGQR
!&gt;  and DORGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h3>subroutine sorbdb4 (integer m, integer p, integer q, real, dimension(ldx11,*) x11, integer ldx11, real, dimension(ldx21,*) x21, integer ldx21, real, dimension(*) theta, real, dimension(*) phi, real, dimension(*) taup1, real, dimension(*) taup2, real, dimension(*) tauq1, real, dimension(*) phantom, real, dimension(*) work, integer lwork, integer info)</h3>
<p><b>SORBDB4</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORBDB4 simultaneously bidiagonalizes the blocks of a tall and skinny
!&gt; matrix X with orthonormal columns:
!&gt;
!&gt;                            [ B11 ]
!&gt;      [ X11 ]   [ P1 |    ] [  0  ]
!&gt;      [-----] = [---------] [-----] Q1**T .
!&gt;      [ X21 ]   [    | P2 ] [ B21 ]
!&gt;                            [  0  ]
!&gt;
!&gt; X11 is P-by-Q, and X21 is (M-P)-by-Q. M-Q must be no larger than P,
!&gt; M-P, or Q. Routines SORBDB1, SORBDB2, and SORBDB3 handle cases in
!&gt; which M-Q is not the minimum dimension.
!&gt;
!&gt; The orthogonal matrices P1, P2, and Q1 are P-by-P, (M-P)-by-(M-P),
!&gt; and (M-Q)-by-(M-Q), respectively. They are represented implicitly by
!&gt; Householder vectors.
!&gt;
!&gt; B11 and B12 are (M-Q)-by-(M-Q) bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           The number of rows X11 plus the number of rows in X21.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;           The number of rows in X11. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;           The number of columns in X11 and X21. 0 &lt;= Q &lt;= M and
!&gt;           M-Q &lt;= min(P,M-P,Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is REAL array, dimension (LDX11,Q)
!&gt;           On entry, the top block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X11) specify reflectors for P1 and
!&gt;           the rows of triu(X11,1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;           The leading dimension of X11. LDX11 &gt;= P.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is REAL array, dimension (LDX21,Q)
!&gt;           On entry, the bottom block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;           The leading dimension of X21. LDX21 &gt;= M-P.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is REAL array, dimension (Q)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is REAL array, dimension (Q-1)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is REAL array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is REAL array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is REAL array, dimension (Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           Q1.
!&gt; </pre>
<p><i>PHANTOM</i></p>

<pre>!&gt;          PHANTOM is REAL array, dimension (M)
!&gt;           The routine computes an M-by-1 column vector Y that is
!&gt;           orthogonal to the columns of [ X11; X21 ]. PHANTOM(1:P) and
!&gt;           PHANTOM(P+1:M) contain Householder vectors for Y(1:P) and
!&gt;           Y(P+1:M), respectively.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;           If LWORK = -1, then a workspace query is assumed; the routine
!&gt;           only calculates the optimal size of the WORK array, returns
!&gt;           this value as the first entry of the WORK array, and no error
!&gt;           message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The upper-bidiagonal blocks B11, B21 are represented implicitly by
!&gt;  angles THETA(1), ..., THETA(Q) and PHI(1), ..., PHI(Q-1). Every entry
!&gt;  in each bidiagonal band is a product of a sine or cosine of a THETA
!&gt;  with a sine or cosine of a PHI. See [1] or SORCSD for details.
!&gt;
!&gt;  P1, P2, and Q1 are represented as products of elementary reflectors.
!&gt;  See SORCSD2BY1 for details on generating P1, P2, and Q1 using SORGQR
!&gt;  and SORGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h3>subroutine zunbdb4 (integer m, integer p, integer q, complex*16, dimension(ldx11,*) x11, integer ldx11, complex*16, dimension(ldx21,*) x21, integer ldx21, double precision, dimension(*) theta, double precision, dimension(*) phi, complex*16, dimension(*) taup1, complex*16, dimension(*) taup2, complex*16, dimension(*) tauq1, complex*16, dimension(*) phantom, complex*16, dimension(*) work, integer lwork, integer info)</h3>
<p><b>ZUNBDB4</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNBDB4 simultaneously bidiagonalizes the blocks of a tall and skinny
!&gt; matrix X with orthonormal columns:
!&gt;
!&gt;                            [ B11 ]
!&gt;      [ X11 ]   [ P1 |    ] [  0  ]
!&gt;      [-----] = [---------] [-----] Q1**T .
!&gt;      [ X21 ]   [    | P2 ] [ B21 ]
!&gt;                            [  0  ]
!&gt;
!&gt; X11 is P-by-Q, and X21 is (M-P)-by-Q. M-Q must be no larger than P,
!&gt; M-P, or Q. Routines ZUNBDB1, ZUNBDB2, and ZUNBDB3 handle cases in
!&gt; which M-Q is not the minimum dimension.
!&gt;
!&gt; The unitary matrices P1, P2, and Q1 are P-by-P, (M-P)-by-(M-P),
!&gt; and (M-Q)-by-(M-Q), respectively. They are represented implicitly by
!&gt; Householder vectors.
!&gt;
!&gt; B11 and B12 are (M-Q)-by-(M-Q) bidiagonal matrices represented
!&gt; implicitly by angles THETA, PHI.
!&gt;
!&gt;</pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           The number of rows X11 plus the number of rows in X21.
!&gt; </pre>
<p><i>P</i></p>

<pre>!&gt;          P is INTEGER
!&gt;           The number of rows in X11. 0 &lt;= P &lt;= M.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is INTEGER
!&gt;           The number of columns in X11 and X21. 0 &lt;= Q &lt;= M and
!&gt;           M-Q &lt;= min(P,M-P,Q).
!&gt; </pre>
<p><i>X11</i></p>

<pre>!&gt;          X11 is COMPLEX*16 array, dimension (LDX11,Q)
!&gt;           On entry, the top block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X11) specify reflectors for P1 and
!&gt;           the rows of triu(X11,1) specify reflectors for Q1.
!&gt; </pre>
<p><i>LDX11</i></p>

<pre>!&gt;          LDX11 is INTEGER
!&gt;           The leading dimension of X11. LDX11 &gt;= P.
!&gt; </pre>
<p><i>X21</i></p>

<pre>!&gt;          X21 is COMPLEX*16 array, dimension (LDX21,Q)
!&gt;           On entry, the bottom block of the matrix X to be reduced. On
!&gt;           exit, the columns of tril(X21) specify reflectors for P2.
!&gt; </pre>
<p><i>LDX21</i></p>

<pre>!&gt;          LDX21 is INTEGER
!&gt;           The leading dimension of X21. LDX21 &gt;= M-P.
!&gt; </pre>
<p><i>THETA</i></p>

<pre>!&gt;          THETA is DOUBLE PRECISION array, dimension (Q)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>PHI</i></p>

<pre>!&gt;          PHI is DOUBLE PRECISION array, dimension (Q-1)
!&gt;           The entries of the bidiagonal blocks B11, B21 are defined by
!&gt;           THETA and PHI. See Further Details.
!&gt; </pre>
<p><i>TAUP1</i></p>

<pre>!&gt;          TAUP1 is COMPLEX*16 array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P1.
!&gt; </pre>
<p><i>TAUP2</i></p>

<pre>!&gt;          TAUP2 is COMPLEX*16 array, dimension (M-Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           P2.
!&gt; </pre>
<p><i>TAUQ1</i></p>

<pre>!&gt;          TAUQ1 is COMPLEX*16 array, dimension (Q)
!&gt;           The scalar factors of the elementary reflectors that define
!&gt;           Q1.
!&gt; </pre>
<p><i>PHANTOM</i></p>

<pre>!&gt;          PHANTOM is COMPLEX*16 array, dimension (M)
!&gt;           The routine computes an M-by-1 column vector Y that is
!&gt;           orthogonal to the columns of [ X11; X21 ]. PHANTOM(1:P) and
!&gt;           PHANTOM(P+1:M) contain Householder vectors for Y(1:P) and
!&gt;           Y(P+1:M), respectively.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LWORK)
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;           The dimension of the array WORK. LWORK &gt;= M-Q.
!&gt;
!&gt;           If LWORK = -1, then a workspace query is assumed; the routine
!&gt;           only calculates the optimal size of the WORK array, returns
!&gt;           this value as the first entry of the WORK array, and no error
!&gt;           message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;           = 0:  successful exit.
!&gt;           &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The upper-bidiagonal blocks B11, B21 are represented implicitly by
!&gt;  angles THETA(1), ..., THETA(Q) and PHI(1), ..., PHI(Q-1). Every entry
!&gt;  in each bidiagonal band is a product of a sine or cosine of a THETA
!&gt;  with a sine or cosine of a PHI. See [1] or ZUNCSD for details.
!&gt;
!&gt;  P1, P2, and Q1 are represented as products of elementary reflectors.
!&gt;  See ZUNCSD2BY1 for details on generating P1, P2, and Q1 using ZUNGQR
!&gt;  and ZUNGLQ.
!&gt; </pre> <p><b>References:</b></p>
<p>[1] Brian D. Sutton. Computing the complete CS decomposition. Numer. Algorithms, 50(1):33-65, 2009.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
