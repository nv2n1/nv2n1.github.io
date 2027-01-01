---
title: "laev2(3)"
name: "laev2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laev2/"
description: "laev2 – laev2: 2x2 eig"
---

<p>laev2 – laev2: 2x2 eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claev2 (a, b, c, rt1, rt2, cs1, sn1) CLAEV2 computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix. subroutine dlaev2 (a, b, c, rt1, rt2, cs1, sn1) DLAEV2 computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix. subroutine slaev2 (a, b, c, rt1, rt2, cs1, sn1) SLAEV2 computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix. subroutine zlaev2 (a, b, c, rt1, rt2, cs1, sn1) ZLAEV2 computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix.</p> <h2>Function Documentation</h2> <h3>subroutine claev2 (complex a, complex b, complex c, real rt1, real rt2, real cs1, complex sn1)</h3>
<p><b>CLAEV2</b> computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAEV2 computes the eigendecomposition of a 2-by-2 Hermitian matrix
!&gt;    [  A         B  ]
!&gt;    [  CONJG(B)  C  ].
!&gt; On return, RT1 is the eigenvalue of larger absolute value, RT2 is the
!&gt; eigenvalue of smaller absolute value, and (CS1,SN1) is the unit right
!&gt; eigenvector for RT1, giving the decomposition
!&gt;
!&gt; [ CS1  CONJG(SN1) ] [    A     B ] [ CS1 -CONJG(SN1) ] = [ RT1  0  ]
!&gt; [-SN1     CS1     ] [ CONJG(B) C ] [ SN1     CS1     ]   [  0  RT2 ].
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is COMPLEX
!&gt;         The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX
!&gt;         The (1,2) element and the conjugate of the (2,1) element of
!&gt;         the 2-by-2 matrix.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX
!&gt;         The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is REAL
!&gt;         The eigenvalue of larger absolute value.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is REAL
!&gt;         The eigenvalue of smaller absolute value.
!&gt; </pre>
<p><i>CS1</i></p>

<pre>!&gt;          CS1 is REAL
!&gt; </pre>
<p><i>SN1</i></p>

<pre>!&gt;          SN1 is COMPLEX
!&gt;         The vector (CS1, SN1) is a unit right eigenvector for RT1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  RT1 is accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  RT2 may be inaccurate if there is massive cancellation in the
!&gt;  determinant A*C-B*B; higher precision or correctly rounded or
!&gt;  correctly truncated arithmetic would be needed to compute RT2
!&gt;  accurately in all cases.
!&gt;
!&gt;  CS1 and SN1 are accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  Overflow is possible only if RT1 is within a factor of 5 of overflow.
!&gt;  Underflow is harmless if the input data is 0 or exceeds
!&gt;     underflow_threshold / macheps.
!&gt; </pre> <h3>subroutine dlaev2 (double precision a, double precision b, double precision c, double precision rt1, double precision rt2, double precision cs1, double precision sn1)</h3>
<p><b>DLAEV2</b> computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAEV2 computes the eigendecomposition of a 2-by-2 symmetric matrix
!&gt;    [  A   B  ]
!&gt;    [  B   C  ].
!&gt; On return, RT1 is the eigenvalue of larger absolute value, RT2 is the
!&gt; eigenvalue of smaller absolute value, and (CS1,SN1) is the unit right
!&gt; eigenvector for RT1, giving the decomposition
!&gt;
!&gt;    [ CS1  SN1 ] [  A   B  ] [ CS1 -SN1 ]  =  [ RT1  0  ]
!&gt;    [-SN1  CS1 ] [  B   C  ] [ SN1  CS1 ]     [  0  RT2 ].
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION
!&gt;          The (1,2) element and the conjugate of the (2,1) element of
!&gt;          the 2-by-2 matrix.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is DOUBLE PRECISION
!&gt;          The eigenvalue of larger absolute value.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is DOUBLE PRECISION
!&gt;          The eigenvalue of smaller absolute value.
!&gt; </pre>
<p><i>CS1</i></p>

<pre>!&gt;          CS1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SN1</i></p>

<pre>!&gt;          SN1 is DOUBLE PRECISION
!&gt;          The vector (CS1, SN1) is a unit right eigenvector for RT1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  RT1 is accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  RT2 may be inaccurate if there is massive cancellation in the
!&gt;  determinant A*C-B*B; higher precision or correctly rounded or
!&gt;  correctly truncated arithmetic would be needed to compute RT2
!&gt;  accurately in all cases.
!&gt;
!&gt;  CS1 and SN1 are accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  Overflow is possible only if RT1 is within a factor of 5 of overflow.
!&gt;  Underflow is harmless if the input data is 0 or exceeds
!&gt;     underflow_threshold / macheps.
!&gt; </pre> <h3>subroutine slaev2 (real a, real b, real c, real rt1, real rt2, real cs1, real sn1)</h3>
<p><b>SLAEV2</b> computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAEV2 computes the eigendecomposition of a 2-by-2 symmetric matrix
!&gt;    [  A   B  ]
!&gt;    [  B   C  ].
!&gt; On return, RT1 is the eigenvalue of larger absolute value, RT2 is the
!&gt; eigenvalue of smaller absolute value, and (CS1,SN1) is the unit right
!&gt; eigenvector for RT1, giving the decomposition
!&gt;
!&gt;    [ CS1  SN1 ] [  A   B  ] [ CS1 -SN1 ]  =  [ RT1  0  ]
!&gt;    [-SN1  CS1 ] [  B   C  ] [ SN1  CS1 ]     [  0  RT2 ].
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL
!&gt;          The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL
!&gt;          The (1,2) element and the conjugate of the (2,1) element of
!&gt;          the 2-by-2 matrix.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;          The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is REAL
!&gt;          The eigenvalue of larger absolute value.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is REAL
!&gt;          The eigenvalue of smaller absolute value.
!&gt; </pre>
<p><i>CS1</i></p>

<pre>!&gt;          CS1 is REAL
!&gt; </pre>
<p><i>SN1</i></p>

<pre>!&gt;          SN1 is REAL
!&gt;          The vector (CS1, SN1) is a unit right eigenvector for RT1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  RT1 is accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  RT2 may be inaccurate if there is massive cancellation in the
!&gt;  determinant A*C-B*B; higher precision or correctly rounded or
!&gt;  correctly truncated arithmetic would be needed to compute RT2
!&gt;  accurately in all cases.
!&gt;
!&gt;  CS1 and SN1 are accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  Overflow is possible only if RT1 is within a factor of 5 of overflow.
!&gt;  Underflow is harmless if the input data is 0 or exceeds
!&gt;     underflow_threshold / macheps.
!&gt; </pre> <h3>subroutine zlaev2 (complex*16 a, complex*16 b, complex*16 c, double precision rt1, double precision rt2, double precision cs1, complex*16 sn1)</h3>
<p><b>ZLAEV2</b> computes the eigenvalues and eigenvectors of a 2-by-2 symmetric/Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAEV2 computes the eigendecomposition of a 2-by-2 Hermitian matrix
!&gt;    [  A         B  ]
!&gt;    [  CONJG(B)  C  ].
!&gt; On return, RT1 is the eigenvalue of larger absolute value, RT2 is the
!&gt; eigenvalue of smaller absolute value, and (CS1,SN1) is the unit right
!&gt; eigenvector for RT1, giving the decomposition
!&gt;
!&gt; [ CS1  CONJG(SN1) ] [    A     B ] [ CS1 -CONJG(SN1) ] = [ RT1  0  ]
!&gt; [-SN1     CS1     ] [ CONJG(B) C ] [ SN1     CS1     ]   [  0  RT2 ].
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is COMPLEX*16
!&gt;         The (1,1) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16
!&gt;         The (1,2) element and the conjugate of the (2,1) element of
!&gt;         the 2-by-2 matrix.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16
!&gt;         The (2,2) element of the 2-by-2 matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is DOUBLE PRECISION
!&gt;         The eigenvalue of larger absolute value.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is DOUBLE PRECISION
!&gt;         The eigenvalue of smaller absolute value.
!&gt; </pre>
<p><i>CS1</i></p>

<pre>!&gt;          CS1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SN1</i></p>

<pre>!&gt;          SN1 is COMPLEX*16
!&gt;         The vector (CS1, SN1) is a unit right eigenvector for RT1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  RT1 is accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  RT2 may be inaccurate if there is massive cancellation in the
!&gt;  determinant A*C-B*B; higher precision or correctly rounded or
!&gt;  correctly truncated arithmetic would be needed to compute RT2
!&gt;  accurately in all cases.
!&gt;
!&gt;  CS1 and SN1 are accurate to a few ulps barring over/underflow.
!&gt;
!&gt;  Overflow is possible only if RT1 is within a factor of 5 of overflow.
!&gt;  Underflow is harmless if the input data is 0 or exceeds
!&gt;     underflow_threshold / macheps.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
