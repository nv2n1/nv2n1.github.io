---
title: "lahr2(3)"
name: "lahr2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lahr2/"
description: "lahr2 – lahr2: step in gehrd"
---

<p>lahr2 – lahr2: step in gehrd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clahr2 (n, k, nb, a, lda, tau, t, ldt, y, ldy) CLAHR2 reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A. subroutine dlahr2 (n, k, nb, a, lda, tau, t, ldt, y, ldy) DLAHR2 reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A. subroutine slahr2 (n, k, nb, a, lda, tau, t, ldt, y, ldy) SLAHR2 reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A. subroutine zlahr2 (n, k, nb, a, lda, tau, t, ldt, y, ldy) ZLAHR2 reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A.</p> <h2>Function Documentation</h2> <h3>subroutine clahr2 (integer n, integer k, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( nb ) tau, complex, dimension( ldt, nb ) t, integer ldt, complex, dimension( ldy, nb ) y, integer ldy)</h3>
<p><b>CLAHR2</b> reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAHR2 reduces the first NB columns of A complex general n-BY-(n-k+1)
!&gt; matrix A so that elements below the k-th subdiagonal are zero. The
!&gt; reduction is performed by an unitary similarity transformation
!&gt; Q**H * A * Q. The routine returns the matrices V and T which determine
!&gt; Q as a block reflector I - V*T*v**H, and also the matrix Y = A * V * T.
!&gt;
!&gt; This is an auxiliary routine called by CGEHRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The offset for the reduction. Elements below the k-th
!&gt;          subdiagonal in the first NB columns are reduced to zero.
!&gt;          K &lt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N-K+1)
!&gt;          On entry, the n-by-(n-k+1) general matrix A.
!&gt;          On exit, the elements on and above the k-th subdiagonal in
!&gt;          the first NB columns are overwritten with the corresponding
!&gt;          elements of the reduced matrix; the elements below the k-th
!&gt;          subdiagonal, with the array TAU, represent the matrix Q as a
!&gt;          product of elementary reflectors. The other columns of A are
!&gt;          unchanged. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,NB)
!&gt;          The upper triangular matrix T.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of nb elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i+k-1) = 0, v(i+k) = 1; v(i+k+1:n) is stored on exit in
!&gt;  A(i+k+1:n,i), and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the (n-k+1)-by-nb matrix
!&gt;  V which is needed, with T and Y, to apply the transformation to the
!&gt;  unreduced part of the matrix, using an update of the form:
!&gt;  A := (I - V*T*V**H) * (A - Y*V**H).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following example
!&gt;  with n = 7, k = 3 and nb = 2:
!&gt;
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( h   h   a   a   a )
!&gt;     ( v1  h   a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This subroutine is a slight modification of LAPACK-3.0's CLAHRD
!&gt;  incorporating improvements proposed by Quintana-Orti and Van de
!&gt;  Gejin. Note that the entries of A(1:K,2:NB) differ from those
!&gt;  returned by the original LAPACK-3.0's CLAHRD routine. (This
!&gt;  subroutine is not backward compatible with LAPACK-3.0's CLAHRD.)
!&gt; </pre> <p><b>References:</b></p>
<p>Gregorio Quintana-Orti and Robert van de Geijn, &quot;Improving theperformance of reduction to Hessenberg form,&quot; ACM Transactions on Mathematical Software, 32(2):180-194, June 2006.</p> <h3>subroutine dlahr2 (integer n, integer k, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( nb ) tau, double precision, dimension( ldt, nb ) t, integer ldt, double precision, dimension( ldy, nb ) y, integer ldy)</h3>
<p><b>DLAHR2</b> reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAHR2 reduces the first NB columns of A real general n-BY-(n-k+1)
!&gt; matrix A so that elements below the k-th subdiagonal are zero. The
!&gt; reduction is performed by an orthogonal similarity transformation
!&gt; Q**T * A * Q. The routine returns the matrices V and T which determine
!&gt; Q as a block reflector I - V*T*V**T, and also the matrix Y = A * V * T.
!&gt;
!&gt; This is an auxiliary routine called by DGEHRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The offset for the reduction. Elements below the k-th
!&gt;          subdiagonal in the first NB columns are reduced to zero.
!&gt;          K &lt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N-K+1)
!&gt;          On entry, the n-by-(n-k+1) general matrix A.
!&gt;          On exit, the elements on and above the k-th subdiagonal in
!&gt;          the first NB columns are overwritten with the corresponding
!&gt;          elements of the reduced matrix; the elements below the k-th
!&gt;          subdiagonal, with the array TAU, represent the matrix Q as a
!&gt;          product of elementary reflectors. The other columns of A are
!&gt;          unchanged. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,NB)
!&gt;          The upper triangular matrix T.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of nb elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i+k-1) = 0, v(i+k) = 1; v(i+k+1:n) is stored on exit in
!&gt;  A(i+k+1:n,i), and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the (n-k+1)-by-nb matrix
!&gt;  V which is needed, with T and Y, to apply the transformation to the
!&gt;  unreduced part of the matrix, using an update of the form:
!&gt;  A := (I - V*T*V**T) * (A - Y*V**T).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following example
!&gt;  with n = 7, k = 3 and nb = 2:
!&gt;
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( h   h   a   a   a )
!&gt;     ( v1  h   a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This subroutine is a slight modification of LAPACK-3.0's DLAHRD
!&gt;  incorporating improvements proposed by Quintana-Orti and Van de
!&gt;  Gejin. Note that the entries of A(1:K,2:NB) differ from those
!&gt;  returned by the original LAPACK-3.0's DLAHRD routine. (This
!&gt;  subroutine is not backward compatible with LAPACK-3.0's DLAHRD.)
!&gt; </pre> <p><b>References:</b></p>
<p>Gregorio Quintana-Orti and Robert van de Geijn, &quot;Improving theperformance of reduction to Hessenberg form,&quot; ACM Transactions on Mathematical Software, 32(2):180-194, June 2006.</p> <h3>subroutine slahr2 (integer n, integer k, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( nb ) tau, real, dimension( ldt, nb ) t, integer ldt, real, dimension( ldy, nb ) y, integer ldy)</h3>
<p><b>SLAHR2</b> reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAHR2 reduces the first NB columns of A real general n-BY-(n-k+1)
!&gt; matrix A so that elements below the k-th subdiagonal are zero. The
!&gt; reduction is performed by an orthogonal similarity transformation
!&gt; Q**T * A * Q. The routine returns the matrices V and T which determine
!&gt; Q as a block reflector I - V*T*V**T, and also the matrix Y = A * V * T.
!&gt;
!&gt; This is an auxiliary routine called by SGEHRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The offset for the reduction. Elements below the k-th
!&gt;          subdiagonal in the first NB columns are reduced to zero.
!&gt;          K &lt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N-K+1)
!&gt;          On entry, the n-by-(n-k+1) general matrix A.
!&gt;          On exit, the elements on and above the k-th subdiagonal in
!&gt;          the first NB columns are overwritten with the corresponding
!&gt;          elements of the reduced matrix; the elements below the k-th
!&gt;          subdiagonal, with the array TAU, represent the matrix Q as a
!&gt;          product of elementary reflectors. The other columns of A are
!&gt;          unchanged. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,NB)
!&gt;          The upper triangular matrix T.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of nb elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**T
!&gt;
!&gt;  where tau is a real scalar, and v is a real vector with
!&gt;  v(1:i+k-1) = 0, v(i+k) = 1; v(i+k+1:n) is stored on exit in
!&gt;  A(i+k+1:n,i), and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the (n-k+1)-by-nb matrix
!&gt;  V which is needed, with T and Y, to apply the transformation to the
!&gt;  unreduced part of the matrix, using an update of the form:
!&gt;  A := (I - V*T*V**T) * (A - Y*V**T).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following example
!&gt;  with n = 7, k = 3 and nb = 2:
!&gt;
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( h   h   a   a   a )
!&gt;     ( v1  h   a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This subroutine is a slight modification of LAPACK-3.0's SLAHRD
!&gt;  incorporating improvements proposed by Quintana-Orti and Van de
!&gt;  Gejin. Note that the entries of A(1:K,2:NB) differ from those
!&gt;  returned by the original LAPACK-3.0's SLAHRD routine. (This
!&gt;  subroutine is not backward compatible with LAPACK-3.0's SLAHRD.)
!&gt; </pre> <p><b>References:</b></p>
<p>Gregorio Quintana-Orti and Robert van de Geijn, &quot;Improving theperformance of reduction to Hessenberg form,&quot; ACM Transactions on Mathematical Software, 32(2):180-194, June 2006.</p> <h3>subroutine zlahr2 (integer n, integer k, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( nb ) tau, complex*16, dimension( ldt, nb ) t, integer ldt, complex*16, dimension( ldy, nb ) y, integer ldy)</h3>
<p><b>ZLAHR2</b> reduces the specified number of first columns of a general rectangular matrix A so that elements below the specified subdiagonal are zero, and returns auxiliary matrices which are needed to apply the transformation to the unreduced part of A.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAHR2 reduces the first NB columns of A complex general n-BY-(n-k+1)
!&gt; matrix A so that elements below the k-th subdiagonal are zero. The
!&gt; reduction is performed by an unitary similarity transformation
!&gt; Q**H * A * Q. The routine returns the matrices V and T which determine
!&gt; Q as a block reflector I - V*T*V**H, and also the matrix Y = A * V * T.
!&gt;
!&gt; This is an auxiliary routine called by ZGEHRD.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The offset for the reduction. Elements below the k-th
!&gt;          subdiagonal in the first NB columns are reduced to zero.
!&gt;          K &lt; N.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The number of columns to be reduced.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N-K+1)
!&gt;          On entry, the n-by-(n-k+1) general matrix A.
!&gt;          On exit, the elements on and above the k-th subdiagonal in
!&gt;          the first NB columns are overwritten with the corresponding
!&gt;          elements of the reduced matrix; the elements below the k-th
!&gt;          subdiagonal, with the array TAU, represent the matrix Q as a
!&gt;          product of elementary reflectors. The other columns of A are
!&gt;          unchanged. See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (NB)
!&gt;          The scalar factors of the elementary reflectors. See Further
!&gt;          Details.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,NB)
!&gt;          The upper triangular matrix T.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.  LDT &gt;= NB.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (LDY,NB)
!&gt;          The n-by-nb matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;          The leading dimension of the array Y. LDY &gt;= N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The matrix Q is represented as a product of nb elementary reflectors
!&gt;
!&gt;     Q = H(1) H(2) . . . H(nb).
!&gt;
!&gt;  Each H(i) has the form
!&gt;
!&gt;     H(i) = I - tau * v * v**H
!&gt;
!&gt;  where tau is a complex scalar, and v is a complex vector with
!&gt;  v(1:i+k-1) = 0, v(i+k) = 1; v(i+k+1:n) is stored on exit in
!&gt;  A(i+k+1:n,i), and tau in TAU(i).
!&gt;
!&gt;  The elements of the vectors v together form the (n-k+1)-by-nb matrix
!&gt;  V which is needed, with T and Y, to apply the transformation to the
!&gt;  unreduced part of the matrix, using an update of the form:
!&gt;  A := (I - V*T*V**H) * (A - Y*V**H).
!&gt;
!&gt;  The contents of A on exit are illustrated by the following example
!&gt;  with n = 7, k = 3 and nb = 2:
!&gt;
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( a   a   a   a   a )
!&gt;     ( h   h   a   a   a )
!&gt;     ( v1  h   a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;     ( v1  v2  a   a   a )
!&gt;
!&gt;  where a denotes an element of the original matrix A, h denotes a
!&gt;  modified element of the upper Hessenberg matrix H, and vi denotes an
!&gt;  element of the vector defining H(i).
!&gt;
!&gt;  This subroutine is a slight modification of LAPACK-3.0's ZLAHRD
!&gt;  incorporating improvements proposed by Quintana-Orti and Van de
!&gt;  Gejin. Note that the entries of A(1:K,2:NB) differ from those
!&gt;  returned by the original LAPACK-3.0's ZLAHRD routine. (This
!&gt;  subroutine is not backward compatible with LAPACK-3.0's ZLAHRD.)
!&gt; </pre> <p><b>References:</b></p>
<p>Gregorio Quintana-Orti and Robert van de Geijn, &quot;Improving theperformance of reduction to Hessenberg form,&quot; ACM Transactions on Mathematical Software, 32(2):180-194, June 2006.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
