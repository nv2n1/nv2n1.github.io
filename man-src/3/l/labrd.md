---
title: "labrd(3)"
name: "labrd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-labrd/"
description: "labrd – labrd: step in gebrd"
---

<p>labrd – labrd: step in gebrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clabrd (m, n, nb, a, lda, d, e, tauq, taup, x, ldx, y, ldy) CLABRD reduces the first nb rows and columns of a general matrix to a bidiagonal form. subroutine dlabrd (m, n, nb, a, lda, d, e, tauq, taup, x, ldx, y, ldy) DLABRD reduces the first nb rows and columns of a general matrix to a bidiagonal form. subroutine slabrd (m, n, nb, a, lda, d, e, tauq, taup, x, ldx, y, ldy) SLABRD reduces the first nb rows and columns of a general matrix to a bidiagonal form. subroutine zlabrd (m, n, nb, a, lda, d, e, tauq, taup, x, ldx, y, ldy) ZLABRD reduces the first nb rows and columns of a general matrix to a bidiagonal form.</p> <h2>Function Documentation</h2> <h3>subroutine clabrd (integer m, integer n, integer nb, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( * ) tauq, complex, dimension( * ) taup, complex, dimension( ldx, * ) x, integer ldx, complex, dimension( ldy, * ) y, integer ldy)</h3>
<p><b>CLABRD</b> reduces the first nb rows and columns of a general matrix to a bidiagonal form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLABRD reduces the first NB rows and columns of a complex general
!&gt; m by n matrix A to upper or lower real bidiagonal form by a unitary
!&gt; transformation Q**H * A * P, and returns the matrices X and Y which
!&gt; are needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If m &gt;= n, A is reduced to upper bidiagonal form; if m &lt; n, to lower
!&gt; bidiagonal form.
!&gt;
!&gt; This is an auxiliary routine called by CGEBRD
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of leading rows and columns of A to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the m by n general matrix to be reduced.
!&gt;          On exit, the first NB rows and columns of the matrix are
!&gt;          overwritten; the rest of the array is unchanged.
!&gt;          If m &gt;= n, elements on and below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the unitary
!&gt;            matrix Q as a product of elementary reflectors; and
!&gt;            elements above the diagonal in the first NB rows, with the
!&gt;            array TAUP, represent the unitary matrix P as a product
!&gt;            of elementary reflectors.
!&gt;          If m &lt; n, elements below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the unitary
!&gt;            matrix Q as a product of elementary reflectors, and
!&gt;            elements on and above the diagonal in the first NB rows,
!&gt;            with the array TAUP, represent the unitary matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (NB)
!&gt;          The diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.  D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (NB)
!&gt;          The off-diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is COMPLEX array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is COMPLEX array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix P. See Further Details.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NB)
!&gt;          The m-by-nb matrix X required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X. LDX &gt;= max(1,M).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb)  and  P = G(1) G(2) . . . G(nb)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**H  and G(i) = I - taup * u * u**H
!&gt;
!&gt;  where tauq and taup are complex scalars, and v and u are complex
!&gt;  vectors.
!&gt;
!&gt;  If m &gt;= n, v(1:i-1) = 0, v(i) = 1, and v(i:m) is stored on exit in
!&gt;  A(i:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+1:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n, v(1:i) = 0, v(i+1) = 1, and v(i+1:m) is stored on exit in
!&gt;  A(i+2:m,i); u(1:i-1) = 0, u(i) = 1, and u(i:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The elements of the vectors v and u together form the m-by-nb matrix
!&gt;  V and the nb-by-n matrix U**H which are needed, with X and Y, to apply
!&gt;  the transformation to the unreduced part of the matrix, using a block
!&gt;  update of the form:  A := A - V*Y**H - X*U**H.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with nb = 2:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  1   1   u1  u1  u1 )           (  1   u1  u1  u1  u1  u1 )
!&gt;    (  v1  1   1   u2  u2 )           (  1   1   u2  u2  u2  u2 )
!&gt;    (  v1  v2  a   a   a  )           (  v1  1   a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )
!&gt;
!&gt;  where a denotes an element of the original matrix which is unchanged,
!&gt;  vi denotes an element of the vector defining H(i), and ui an element
!&gt;  of the vector defining G(i).
!&gt; </pre> <h3>subroutine dlabrd (integer m, integer n, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) tauq, double precision, dimension( * ) taup, double precision, dimension( ldx, * ) x, integer ldx, double precision, dimension( ldy, * ) y, integer ldy)</h3>
<p><b>DLABRD</b> reduces the first nb rows and columns of a general matrix to a bidiagonal form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLABRD reduces the first NB rows and columns of a real general
!&gt; m by n matrix A to upper or lower bidiagonal form by an orthogonal
!&gt; transformation Q**T * A * P, and returns the matrices X and Y which
!&gt; are needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If m &gt;= n, A is reduced to upper bidiagonal form; if m &lt; n, to lower
!&gt; bidiagonal form.
!&gt;
!&gt; This is an auxiliary routine called by DGEBRD
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of leading rows and columns of A to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the m by n general matrix to be reduced.
!&gt;          On exit, the first NB rows and columns of the matrix are
!&gt;          overwritten; the rest of the array is unchanged.
!&gt;          If m &gt;= n, elements on and below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the orthogonal
!&gt;            matrix Q as a product of elementary reflectors; and
!&gt;            elements above the diagonal in the first NB rows, with the
!&gt;            array TAUP, represent the orthogonal matrix P as a product
!&gt;            of elementary reflectors.
!&gt;          If m &lt; n, elements below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the orthogonal
!&gt;            matrix Q as a product of elementary reflectors, and
!&gt;            elements on and above the diagonal in the first NB rows,
!&gt;            with the array TAUP, represent the orthogonal matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (NB)
!&gt;          The diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.  D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (NB)
!&gt;          The off-diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is DOUBLE PRECISION array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is DOUBLE PRECISION array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix P. See Further Details.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NB)
!&gt;          The m-by-nb matrix X required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X. LDX &gt;= max(1,M).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb)  and  P = G(1) G(2) . . . G(nb)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**T  and G(i) = I - taup * u * u**T
!&gt;
!&gt;  where tauq and taup are real scalars, and v and u are real vectors.
!&gt;
!&gt;  If m &gt;= n, v(1:i-1) = 0, v(i) = 1, and v(i:m) is stored on exit in
!&gt;  A(i:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+1:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n, v(1:i) = 0, v(i+1) = 1, and v(i+1:m) is stored on exit in
!&gt;  A(i+2:m,i); u(1:i-1) = 0, u(i) = 1, and u(i:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The elements of the vectors v and u together form the m-by-nb matrix
!&gt;  V and the nb-by-n matrix U**T which are needed, with X and Y, to apply
!&gt;  the transformation to the unreduced part of the matrix, using a block
!&gt;  update of the form:  A := A - V*Y**T - X*U**T.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with nb = 2:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  1   1   u1  u1  u1 )           (  1   u1  u1  u1  u1  u1 )
!&gt;    (  v1  1   1   u2  u2 )           (  1   1   u2  u2  u2  u2 )
!&gt;    (  v1  v2  a   a   a  )           (  v1  1   a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )
!&gt;
!&gt;  where a denotes an element of the original matrix which is unchanged,
!&gt;  vi denotes an element of the vector defining H(i), and ui an element
!&gt;  of the vector defining G(i).
!&gt; </pre> <h3>subroutine slabrd (integer m, integer n, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) tauq, real, dimension( * ) taup, real, dimension( ldx, * ) x, integer ldx, real, dimension( ldy, * ) y, integer ldy)</h3>
<p><b>SLABRD</b> reduces the first nb rows and columns of a general matrix to a bidiagonal form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLABRD reduces the first NB rows and columns of a real general
!&gt; m by n matrix A to upper or lower bidiagonal form by an orthogonal
!&gt; transformation Q**T * A * P, and returns the matrices X and Y which
!&gt; are needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If m &gt;= n, A is reduced to upper bidiagonal form; if m &lt; n, to lower
!&gt; bidiagonal form.
!&gt;
!&gt; This is an auxiliary routine called by SGEBRD
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of leading rows and columns of A to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the m by n general matrix to be reduced.
!&gt;          On exit, the first NB rows and columns of the matrix are
!&gt;          overwritten; the rest of the array is unchanged.
!&gt;          If m &gt;= n, elements on and below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the orthogonal
!&gt;            matrix Q as a product of elementary reflectors; and
!&gt;            elements above the diagonal in the first NB rows, with the
!&gt;            array TAUP, represent the orthogonal matrix P as a product
!&gt;            of elementary reflectors.
!&gt;          If m &lt; n, elements below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the orthogonal
!&gt;            matrix Q as a product of elementary reflectors, and
!&gt;            elements on and above the diagonal in the first NB rows,
!&gt;            with the array TAUP, represent the orthogonal matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (NB)
!&gt;          The diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.  D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (NB)
!&gt;          The off-diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is REAL array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is REAL array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the orthogonal matrix P. See Further Details.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NB)
!&gt;          The m-by-nb matrix X required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X. LDX &gt;= max(1,M).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb)  and  P = G(1) G(2) . . . G(nb)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**T  and G(i) = I - taup * u * u**T
!&gt;
!&gt;  where tauq and taup are real scalars, and v and u are real vectors.
!&gt;
!&gt;  If m &gt;= n, v(1:i-1) = 0, v(i) = 1, and v(i:m) is stored on exit in
!&gt;  A(i:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+1:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n, v(1:i) = 0, v(i+1) = 1, and v(i+1:m) is stored on exit in
!&gt;  A(i+2:m,i); u(1:i-1) = 0, u(i) = 1, and u(i:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The elements of the vectors v and u together form the m-by-nb matrix
!&gt;  V and the nb-by-n matrix U**T which are needed, with X and Y, to apply
!&gt;  the transformation to the unreduced part of the matrix, using a block
!&gt;  update of the form:  A := A - V*Y**T - X*U**T.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with nb = 2:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  1   1   u1  u1  u1 )           (  1   u1  u1  u1  u1  u1 )
!&gt;    (  v1  1   1   u2  u2 )           (  1   1   u2  u2  u2  u2 )
!&gt;    (  v1  v2  a   a   a  )           (  v1  1   a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )
!&gt;
!&gt;  where a denotes an element of the original matrix which is unchanged,
!&gt;  vi denotes an element of the vector defining H(i), and ui an element
!&gt;  of the vector defining G(i).
!&gt; </pre> <h3>subroutine zlabrd (integer m, integer n, integer nb, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( * ) tauq, complex*16, dimension( * ) taup, complex*16, dimension( ldx, * ) x, integer ldx, complex*16, dimension( ldy, * ) y, integer ldy)</h3>
<p><b>ZLABRD</b> reduces the first nb rows and columns of a general matrix to a bidiagonal form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLABRD reduces the first NB rows and columns of a complex general
!&gt; m by n matrix A to upper or lower real bidiagonal form by a unitary
!&gt; transformation Q**H * A * P, and returns the matrices X and Y which
!&gt; are needed to apply the transformation to the unreduced part of A.
!&gt;
!&gt; If m &gt;= n, A is reduced to upper bidiagonal form; if m &lt; n, to lower
!&gt; bidiagonal form.
!&gt;
!&gt; This is an auxiliary routine called by ZGEBRD
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows in the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns in the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of leading rows and columns of A to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the m by n general matrix to be reduced.
!&gt;          On exit, the first NB rows and columns of the matrix are
!&gt;          overwritten; the rest of the array is unchanged.
!&gt;          If m &gt;= n, elements on and below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the unitary
!&gt;            matrix Q as a product of elementary reflectors; and
!&gt;            elements above the diagonal in the first NB rows, with the
!&gt;            array TAUP, represent the unitary matrix P as a product
!&gt;            of elementary reflectors.
!&gt;          If m &lt; n, elements below the diagonal in the first NB
!&gt;            columns, with the array TAUQ, represent the unitary
!&gt;            matrix Q as a product of elementary reflectors, and
!&gt;            elements on and above the diagonal in the first NB rows,
!&gt;            with the array TAUP, represent the unitary matrix P as
!&gt;            a product of elementary reflectors.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (NB)
!&gt;          The diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.  D(i) = A(i,i).
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (NB)
!&gt;          The off-diagonal elements of the first NB rows and columns of
!&gt;          the reduced matrix.
!&gt; </pre>
<p><i>TAUQ</i></p>

<pre>!&gt;          TAUQ is COMPLEX*16 array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix Q. See Further Details.
!&gt; </pre>
<p><i>TAUP</i></p>

<pre>!&gt;          TAUP is COMPLEX*16 array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors which
!&gt;          represent the unitary matrix P. See Further Details.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NB)
!&gt;          The m-by-nb matrix X required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X. LDX &gt;= max(1,M).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y required to update the unreduced part
!&gt;          of A.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrices Q and P are represented as products of elementary
!&gt;  reflectors:
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb)  and  P = G(1) G(2) . . . G(nb)
!&gt;
!&gt;  Each H(i) and G(i) has the form:
!&gt;
!&gt;     H(i) = I - tauq * v * v**H  and G(i) = I - taup * u * u**H
!&gt;
!&gt;  where tauq and taup are complex scalars, and v and u are complex
!&gt;  vectors.
!&gt;
!&gt;  If m &gt;= n, v(1:i-1) = 0, v(i) = 1, and v(i:m) is stored on exit in
!&gt;  A(i:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+1:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  If m &lt; n, v(1:i) = 0, v(i+1) = 1, and v(i+1:m) is stored on exit in
!&gt;  A(i+2:m,i); u(1:i-1) = 0, u(i) = 1, and u(i:n) is stored on exit in
!&gt;  A(i,i+1:n); tauq is stored in TAUQ(i) and taup in TAUP(i).
!&gt;
!&gt;  The elements of the vectors v and u together form the m-by-nb matrix
!&gt;  V and the nb-by-n matrix U**H which are needed, with X and Y, to apply
!&gt;  the transformation to the unreduced part of the matrix, using a block
!&gt;  update of the form:  A := A - V*Y**H - X*U**H.
!&gt;
!&gt;  The contents of A on exit are illustrated by the following examples
!&gt;  with nb = 2:
!&gt;
!&gt;  m = 6 and n = 5 (m &gt; n):          m = 5 and n = 6 (m &lt; n):
!&gt;
!&gt;    (  1   1   u1  u1  u1 )           (  1   u1  u1  u1  u1  u1 )
!&gt;    (  v1  1   1   u2  u2 )           (  1   1   u2  u2  u2  u2 )
!&gt;    (  v1  v2  a   a   a  )           (  v1  1   a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )           (  v1  v2  a   a   a   a  )
!&gt;    (  v1  v2  a   a   a  )
!&gt;
!&gt;  where a denotes an element of the original matrix which is unchanged,
!&gt;  vi denotes an element of the vector defining H(i), and ui an element
!&gt;  of the vector defining G(i).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
