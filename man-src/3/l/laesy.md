---
title: "laesy(3)"
name: "laesy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laesy/"
description: "laesy – laesy: 2x2 eig"
---

<p>laesy – laesy: 2x2 eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claesy (a, b, c, rt1, rt2, evscal, cs1, sn1) CLAESY computes the eigenvalues and eigenvectors of a 2-by-2 complex symmetric matrix. subroutine zlaesy (a, b, c, rt1, rt2, evscal, cs1, sn1) ZLAESY computes the eigenvalues and eigenvectors of a 2-by-2 complex symmetric matrix.</p> <h2>Function Documentation</h2> <h3>subroutine claesy (complex a, complex b, complex c, complex rt1, complex rt2, complex evscal, complex cs1, complex sn1)</h3>
<p><b>CLAESY</b> computes the eigenvalues and eigenvectors of a 2-by-2 complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAESY computes the eigendecomposition of a 2-by-2 symmetric matrix
!&gt;    ( ( A, B );( B, C ) )
!&gt; provided the norm of the matrix of eigenvectors is larger than
!&gt; some threshold value.
!&gt;
!&gt; RT1 is the eigenvalue of larger absolute value, and RT2 of
!&gt; smaller absolute value.  If the eigenvectors are computed, then
!&gt; on return ( CS1, SN1 ) is the unit eigenvector for RT1, hence
!&gt;
!&gt; [  CS1     SN1   ] . [ A  B ] . [ CS1    -SN1   ] = [ RT1  0  ]
!&gt; [ -SN1     CS1   ]   [ B  C ]   [ SN1     CS1   ]   [  0  RT2 ]
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is COMPLEX
!&gt;          The ( 1, 1 ) element of input matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX
!&gt;          The ( 1, 2 ) element of input matrix.  The ( 2, 1 ) element
!&gt;          is also given by B, since the 2-by-2 matrix is symmetric.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX
!&gt;          The ( 2, 2 ) element of input matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is COMPLEX
!&gt;          The eigenvalue of larger modulus.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is COMPLEX
!&gt;          The eigenvalue of smaller modulus.
!&gt; </pre>
<p><i>EVSCAL</i></p>

<pre>!&gt;          EVSCAL is COMPLEX
!&gt;          The complex value by which the eigenvector matrix was scaled
!&gt;          to make it orthonormal.  If EVSCAL is zero, the eigenvectors
!&gt;          were not computed.  This means one of two things:  the 2-by-2
!&gt;          matrix could not be diagonalized, or the norm of the matrix
!&gt;          of eigenvectors before scaling was larger than the threshold
!&gt;          value THRESH (set below).
!&gt; </pre>
<p><i>CS1</i></p>

<pre>!&gt;          CS1 is COMPLEX
!&gt; </pre>
<p><i>SN1</i></p>

<pre>!&gt;          SN1 is COMPLEX
!&gt;          If EVSCAL .NE. 0,  ( CS1, SN1 ) is the unit right eigenvector
!&gt;          for RT1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaesy (complex*16 a, complex*16 b, complex*16 c, complex*16 rt1, complex*16 rt2, complex*16 evscal, complex*16 cs1, complex*16 sn1)</h3>
<p><b>ZLAESY</b> computes the eigenvalues and eigenvectors of a 2-by-2 complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAESY computes the eigendecomposition of a 2-by-2 symmetric matrix
!&gt;    ( ( A, B );( B, C ) )
!&gt; provided the norm of the matrix of eigenvectors is larger than
!&gt; some threshold value.
!&gt;
!&gt; RT1 is the eigenvalue of larger absolute value, and RT2 of
!&gt; smaller absolute value.  If the eigenvectors are computed, then
!&gt; on return ( CS1, SN1 ) is the unit eigenvector for RT1, hence
!&gt;
!&gt; [  CS1     SN1   ] . [ A  B ] . [ CS1    -SN1   ] = [ RT1  0  ]
!&gt; [ -SN1     CS1   ]   [ B  C ]   [ SN1     CS1   ]   [  0  RT2 ]
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is COMPLEX*16
!&gt;          The ( 1, 1 ) element of input matrix.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16
!&gt;          The ( 1, 2 ) element of input matrix.  The ( 2, 1 ) element
!&gt;          is also given by B, since the 2-by-2 matrix is symmetric.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16
!&gt;          The ( 2, 2 ) element of input matrix.
!&gt; </pre>
<p><i>RT1</i></p>

<pre>!&gt;          RT1 is COMPLEX*16
!&gt;          The eigenvalue of larger modulus.
!&gt; </pre>
<p><i>RT2</i></p>

<pre>!&gt;          RT2 is COMPLEX*16
!&gt;          The eigenvalue of smaller modulus.
!&gt; </pre>
<p><i>EVSCAL</i></p>

<pre>!&gt;          EVSCAL is COMPLEX*16
!&gt;          The complex value by which the eigenvector matrix was scaled
!&gt;          to make it orthonormal.  If EVSCAL is zero, the eigenvectors
!&gt;          were not computed.  This means one of two things:  the 2-by-2
!&gt;          matrix could not be diagonalized, or the norm of the matrix
!&gt;          of eigenvectors before scaling was larger than the threshold
!&gt;          value THRESH (set below).
!&gt; </pre>
<p><i>CS1</i></p>

<pre>!&gt;          CS1 is COMPLEX*16
!&gt; </pre>
<p><i>SN1</i></p>

<pre>!&gt;          SN1 is COMPLEX*16
!&gt;          If EVSCAL .NE. 0,  ( CS1, SN1 ) is the unit right eigenvector
!&gt;          for RT1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
