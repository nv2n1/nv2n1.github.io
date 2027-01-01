---
title: "lanv2(3)"
name: "lanv2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lanv2/"
description: "lanv2 – lanv2: 2x2 Schur factor"
---

<p>lanv2 – lanv2: 2x2 Schur factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlanv2 (a, b, c, d, rt1r, rt1i, rt2r, rt2i, cs, sn) DLANV2 computes the Schur factorization of a real 2-by-2 nonsymmetric matrix in standard form. subroutine slanv2 (a, b, c, d, rt1r, rt1i, rt2r, rt2i, cs, sn) SLANV2 computes the Schur factorization of a real 2-by-2 nonsymmetric matrix in standard form.</p> <h2>Function Documentation</h2> <h3>subroutine dlanv2 (double precision a, double precision b, double precision c, double precision d, double precision rt1r, double precision rt1i, double precision rt2r, double precision rt2i, double precision cs, double precision sn)</h3>
<p><b>DLANV2</b> computes the Schur factorization of a real 2-by-2 nonsymmetric matrix in standard form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLANV2 computes the Schur factorization of a real 2-by-2 nonsymmetric
!&gt; matrix in standard form:
!&gt;
!&gt;      [ A  B ] = [ CS -SN ] [ AA  BB ] [ CS  SN ]
!&gt;      [ C  D ]   [ SN  CS ] [ CC  DD ] [-SN  CS ]
!&gt;
!&gt; where either
!&gt; 1) CC = 0 so that AA and DD are real eigenvalues of the matrix, or
!&gt; 2) AA = DD and BB*CC &lt; 0, so that AA + or - sqrt(BB*CC) are complex
!&gt; conjugate eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION
!&gt;          On entry, the elements of the input matrix.
!&gt;          On exit, they are overwritten by the elements of the
!&gt;          standardised Schur form.
!&gt; </pre>
<p><i>RT1R</i></p>

<pre>!&gt;          RT1R is DOUBLE PRECISION
!&gt; </pre>
<p><i>RT1I</i></p>

<pre>!&gt;          RT1I is DOUBLE PRECISION
!&gt; </pre>
<p><i>RT2R</i></p>

<pre>!&gt;          RT2R is DOUBLE PRECISION
!&gt; </pre>
<p><i>RT2I</i></p>

<pre>!&gt;          RT2I is DOUBLE PRECISION
!&gt;          The real and imaginary parts of the eigenvalues. If the
!&gt;          eigenvalues are a complex conjugate pair, RT1I &gt; 0.
!&gt; </pre>
<p><i>CS</i></p>

<pre>!&gt;          CS is DOUBLE PRECISION
!&gt; </pre>
<p><i>SN</i></p>

<pre>!&gt;          SN is DOUBLE PRECISION
!&gt;          Parameters of the rotation matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by V. Sima, Research Institute for Informatics, Bucharest,
!&gt;  Romania, to reduce the risk of cancellation errors,
!&gt;  when computing real eigenvalues, and to ensure, if possible, that
!&gt;  abs(RT1R) &gt;= abs(RT2R).
!&gt; </pre> <h3>subroutine slanv2 (real a, real b, real c, real d, real rt1r, real rt1i, real rt2r, real rt2i, real cs, real sn)</h3>
<p><b>SLANV2</b> computes the Schur factorization of a real 2-by-2 nonsymmetric matrix in standard form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLANV2 computes the Schur factorization of a real 2-by-2 nonsymmetric
!&gt; matrix in standard form:
!&gt;
!&gt;      [ A  B ] = [ CS -SN ] [ AA  BB ] [ CS  SN ]
!&gt;      [ C  D ]   [ SN  CS ] [ CC  DD ] [-SN  CS ]
!&gt;
!&gt; where either
!&gt; 1) CC = 0 so that AA and DD are real eigenvalues of the matrix, or
!&gt; 2) AA = DD and BB*CC &lt; 0, so that AA + or - sqrt(BB*CC) are complex
!&gt; conjugate eigenvalues.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL
!&gt;          On entry, the elements of the input matrix.
!&gt;          On exit, they are overwritten by the elements of the
!&gt;          standardised Schur form.
!&gt; </pre>
<p><i>RT1R</i></p>

<pre>!&gt;          RT1R is REAL
!&gt; </pre>
<p><i>RT1I</i></p>

<pre>!&gt;          RT1I is REAL
!&gt; </pre>
<p><i>RT2R</i></p>

<pre>!&gt;          RT2R is REAL
!&gt; </pre>
<p><i>RT2I</i></p>

<pre>!&gt;          RT2I is REAL
!&gt;          The real and imaginary parts of the eigenvalues. If the
!&gt;          eigenvalues are a complex conjugate pair, RT1I &gt; 0.
!&gt; </pre>
<p><i>CS</i></p>

<pre>!&gt;          CS is REAL
!&gt; </pre>
<p><i>SN</i></p>

<pre>!&gt;          SN is REAL
!&gt;          Parameters of the rotation matrix.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Modified by V. Sima, Research Institute for Informatics, Bucharest,
!&gt;  Romania, to reduce the risk of cancellation errors,
!&gt;  when computing real eigenvalues, and to ensure, if possible, that
!&gt;  abs(RT1R) &gt;= abs(RT2R).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
