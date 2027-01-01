---
title: "lags2(3)"
name: "lags2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lags2/"
description: "lags2 – lags2: 2x2 orthogonal factor, step in tgsja"
---

<p>lags2 – lags2: 2x2 orthogonal factor, step in tgsja</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clags2 (upper, a1, a2, a3, b1, b2, b3, csu, snu, csv, snv, csq, snq) CLAGS2 subroutine dlags2 (upper, a1, a2, a3, b1, b2, b3, csu, snu, csv, snv, csq, snq) DLAGS2 computes 2-by-2 orthogonal matrices U, V, and Q, and applies them to matrices A and B such that the rows of the transformed A and B are parallel. subroutine slags2 (upper, a1, a2, a3, b1, b2, b3, csu, snu, csv, snv, csq, snq) SLAGS2 computes 2-by-2 orthogonal matrices U, V, and Q, and applies them to matrices A and B such that the rows of the transformed A and B are parallel. subroutine zlags2 (upper, a1, a2, a3, b1, b2, b3, csu, snu, csv, snv, csq, snq) ZLAGS2</p> <h2>Function Documentation</h2> <h3>subroutine clags2 (logical upper, real a1, complex a2, real a3, real b1, complex b2, real b3, real csu, complex snu, real csv, complex snv, real csq, complex snq)</h3>
<p><b>CLAGS2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAGS2 computes 2-by-2 unitary matrices U, V and Q, such
!&gt; that if ( UPPER ) then
!&gt;
!&gt;           U**H *A*Q = U**H *( A1 A2 )*Q = ( x  0  )
!&gt;                             ( 0  A3 )     ( x  x  )
!&gt; and
!&gt;           V**H*B*Q = V**H *( B1 B2 )*Q = ( x  0  )
!&gt;                            ( 0  B3 )     ( x  x  )
!&gt;
!&gt; or if ( .NOT.UPPER ) then
!&gt;
!&gt;           U**H *A*Q = U**H *( A1 0  )*Q = ( x  x  )
!&gt;                             ( A2 A3 )     ( 0  x  )
!&gt; and
!&gt;           V**H *B*Q = V**H *( B1 0  )*Q = ( x  x  )
!&gt;                             ( B2 B3 )     ( 0  x  )
!&gt; where
!&gt;
!&gt;   U = (   CSU    SNU ), V = (  CSV    SNV ),
!&gt;       ( -SNU**H  CSU )      ( -SNV**H CSV )
!&gt;
!&gt;   Q = (   CSQ    SNQ )
!&gt;       ( -SNQ**H  CSQ )
!&gt;
!&gt; The rows of the transformed A and B are parallel. Moreover, if the
!&gt; input 2-by-2 matrix A is not zero, then the transformed (1,1) entry
!&gt; of A is not zero. If the input matrices A and B are both not zero,
!&gt; then the transformed (2,2) element of B is not zero, except when the
!&gt; first rows of input A and B are parallel and the second rows are
!&gt; zero.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPPER</i></p>
<pre>!&gt;          UPPER is LOGICAL
!&gt;          = .TRUE.: the input matrices A and B are upper triangular.
!&gt;          = .FALSE.: the input matrices A and B are lower triangular.
!&gt; </pre>
<p><i>A1</i></p>

<pre>!&gt;          A1 is REAL
!&gt; </pre>
<p><i>A2</i></p>

<pre>!&gt;          A2 is COMPLEX
!&gt; </pre>
<p><i>A3</i></p>

<pre>!&gt;          A3 is REAL
!&gt;          On entry, A1, A2 and A3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix A.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is REAL
!&gt; </pre>
<p><i>B2</i></p>

<pre>!&gt;          B2 is COMPLEX
!&gt; </pre>
<p><i>B3</i></p>

<pre>!&gt;          B3 is REAL
!&gt;          On entry, B1, B2 and B3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix B.
!&gt; </pre>
<p><i>CSU</i></p>

<pre>!&gt;          CSU is REAL
!&gt; </pre>
<p><i>SNU</i></p>

<pre>!&gt;          SNU is COMPLEX
!&gt;          The desired unitary matrix U.
!&gt; </pre>
<p><i>CSV</i></p>

<pre>!&gt;          CSV is REAL
!&gt; </pre>
<p><i>SNV</i></p>

<pre>!&gt;          SNV is COMPLEX
!&gt;          The desired unitary matrix V.
!&gt; </pre>
<p><i>CSQ</i></p>

<pre>!&gt;          CSQ is REAL
!&gt; </pre>
<p><i>SNQ</i></p>

<pre>!&gt;          SNQ is COMPLEX
!&gt;          The desired unitary matrix Q.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlags2 (logical upper, double precision a1, double precision a2, double precision a3, double precision b1, double precision b2, double precision b3, double precision csu, double precision snu, double precision csv, double precision snv, double precision csq, double precision snq)</h3>
<p><b>DLAGS2</b> computes 2-by-2 orthogonal matrices U, V, and Q, and applies them to matrices A and B such that the rows of the transformed A and B are parallel.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAGS2 computes 2-by-2 orthogonal matrices U, V and Q, such
!&gt; that if ( UPPER ) then
!&gt;
!&gt;           U**T *A*Q = U**T *( A1 A2 )*Q = ( x  0  )
!&gt;                             ( 0  A3 )     ( x  x  )
!&gt; and
!&gt;           V**T*B*Q = V**T *( B1 B2 )*Q = ( x  0  )
!&gt;                            ( 0  B3 )     ( x  x  )
!&gt;
!&gt; or if ( .NOT.UPPER ) then
!&gt;
!&gt;           U**T *A*Q = U**T *( A1 0  )*Q = ( x  x  )
!&gt;                             ( A2 A3 )     ( 0  x  )
!&gt; and
!&gt;           V**T*B*Q = V**T*( B1 0  )*Q = ( x  x  )
!&gt;                           ( B2 B3 )     ( 0  x  )
!&gt;
!&gt; The rows of the transformed A and B are parallel, where
!&gt;
!&gt;   U = (  CSU  SNU ), V = (  CSV SNV ), Q = (  CSQ   SNQ )
!&gt;       ( -SNU  CSU )      ( -SNV CSV )      ( -SNQ   CSQ )
!&gt;
!&gt; Z**T denotes the transpose of Z.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPPER</i></p>
<pre>!&gt;          UPPER is LOGICAL
!&gt;          = .TRUE.: the input matrices A and B are upper triangular.
!&gt;          = .FALSE.: the input matrices A and B are lower triangular.
!&gt; </pre>
<p><i>A1</i></p>

<pre>!&gt;          A1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>A2</i></p>

<pre>!&gt;          A2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>A3</i></p>

<pre>!&gt;          A3 is DOUBLE PRECISION
!&gt;          On entry, A1, A2 and A3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix A.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>B2</i></p>

<pre>!&gt;          B2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>B3</i></p>

<pre>!&gt;          B3 is DOUBLE PRECISION
!&gt;          On entry, B1, B2 and B3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix B.
!&gt; </pre>
<p><i>CSU</i></p>

<pre>!&gt;          CSU is DOUBLE PRECISION
!&gt; </pre>
<p><i>SNU</i></p>

<pre>!&gt;          SNU is DOUBLE PRECISION
!&gt;          The desired orthogonal matrix U.
!&gt; </pre>
<p><i>CSV</i></p>

<pre>!&gt;          CSV is DOUBLE PRECISION
!&gt; </pre>
<p><i>SNV</i></p>

<pre>!&gt;          SNV is DOUBLE PRECISION
!&gt;          The desired orthogonal matrix V.
!&gt; </pre>
<p><i>CSQ</i></p>

<pre>!&gt;          CSQ is DOUBLE PRECISION
!&gt; </pre>
<p><i>SNQ</i></p>

<pre>!&gt;          SNQ is DOUBLE PRECISION
!&gt;          The desired orthogonal matrix Q.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slags2 (logical upper, real a1, real a2, real a3, real b1, real b2, real b3, real csu, real snu, real csv, real snv, real csq, real snq)</h3>
<p><b>SLAGS2</b> computes 2-by-2 orthogonal matrices U, V, and Q, and applies them to matrices A and B such that the rows of the transformed A and B are parallel.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAGS2 computes 2-by-2 orthogonal matrices U, V and Q, such
!&gt; that if ( UPPER ) then
!&gt;
!&gt;           U**T *A*Q = U**T *( A1 A2 )*Q = ( x  0  )
!&gt;                             ( 0  A3 )     ( x  x  )
!&gt; and
!&gt;           V**T*B*Q = V**T *( B1 B2 )*Q = ( x  0  )
!&gt;                            ( 0  B3 )     ( x  x  )
!&gt;
!&gt; or if ( .NOT.UPPER ) then
!&gt;
!&gt;           U**T *A*Q = U**T *( A1 0  )*Q = ( x  x  )
!&gt;                             ( A2 A3 )     ( 0  x  )
!&gt; and
!&gt;           V**T*B*Q = V**T*( B1 0  )*Q = ( x  x  )
!&gt;                           ( B2 B3 )     ( 0  x  )
!&gt;
!&gt; The rows of the transformed A and B are parallel, where
!&gt;
!&gt;   U = (  CSU  SNU ), V = (  CSV SNV ), Q = (  CSQ   SNQ )
!&gt;       ( -SNU  CSU )      ( -SNV CSV )      ( -SNQ   CSQ )
!&gt;
!&gt; Z**T denotes the transpose of Z.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPPER</i></p>
<pre>!&gt;          UPPER is LOGICAL
!&gt;          = .TRUE.: the input matrices A and B are upper triangular.
!&gt;          = .FALSE.: the input matrices A and B are lower triangular.
!&gt; </pre>
<p><i>A1</i></p>

<pre>!&gt;          A1 is REAL
!&gt; </pre>
<p><i>A2</i></p>

<pre>!&gt;          A2 is REAL
!&gt; </pre>
<p><i>A3</i></p>

<pre>!&gt;          A3 is REAL
!&gt;          On entry, A1, A2 and A3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix A.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is REAL
!&gt; </pre>
<p><i>B2</i></p>

<pre>!&gt;          B2 is REAL
!&gt; </pre>
<p><i>B3</i></p>

<pre>!&gt;          B3 is REAL
!&gt;          On entry, B1, B2 and B3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix B.
!&gt; </pre>
<p><i>CSU</i></p>

<pre>!&gt;          CSU is REAL
!&gt; </pre>
<p><i>SNU</i></p>

<pre>!&gt;          SNU is REAL
!&gt;          The desired orthogonal matrix U.
!&gt; </pre>
<p><i>CSV</i></p>

<pre>!&gt;          CSV is REAL
!&gt; </pre>
<p><i>SNV</i></p>

<pre>!&gt;          SNV is REAL
!&gt;          The desired orthogonal matrix V.
!&gt; </pre>
<p><i>CSQ</i></p>

<pre>!&gt;          CSQ is REAL
!&gt; </pre>
<p><i>SNQ</i></p>

<pre>!&gt;          SNQ is REAL
!&gt;          The desired orthogonal matrix Q.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlags2 (logical upper, double precision a1, complex*16 a2, double precision a3, double precision b1, complex*16 b2, double precision b3, double precision csu, complex*16 snu, double precision csv, complex*16 snv, double precision csq, complex*16 snq)</h3>
<p><b>ZLAGS2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAGS2 computes 2-by-2 unitary matrices U, V and Q, such
!&gt; that if ( UPPER ) then
!&gt;
!&gt;           U**H *A*Q = U**H *( A1 A2 )*Q = ( x  0  )
!&gt;                             ( 0  A3 )     ( x  x  )
!&gt; and
!&gt;           V**H*B*Q = V**H *( B1 B2 )*Q = ( x  0  )
!&gt;                            ( 0  B3 )     ( x  x  )
!&gt;
!&gt; or if ( .NOT.UPPER ) then
!&gt;
!&gt;           U**H *A*Q = U**H *( A1 0  )*Q = ( x  x  )
!&gt;                             ( A2 A3 )     ( 0  x  )
!&gt; and
!&gt;           V**H *B*Q = V**H *( B1 0  )*Q = ( x  x  )
!&gt;                             ( B2 B3 )     ( 0  x  )
!&gt; where
!&gt;
!&gt;   U = (   CSU    SNU ), V = (  CSV    SNV ),
!&gt;       ( -SNU**H  CSU )      ( -SNV**H CSV )
!&gt;
!&gt;   Q = (   CSQ    SNQ )
!&gt;       ( -SNQ**H  CSQ )
!&gt;
!&gt; The rows of the transformed A and B are parallel. Moreover, if the
!&gt; input 2-by-2 matrix A is not zero, then the transformed (1,1) entry
!&gt; of A is not zero. If the input matrices A and B are both not zero,
!&gt; then the transformed (2,2) element of B is not zero, except when the
!&gt; first rows of input A and B are parallel and the second rows are
!&gt; zero.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPPER</i></p>
<pre>!&gt;          UPPER is LOGICAL
!&gt;          = .TRUE.: the input matrices A and B are upper triangular.
!&gt;          = .FALSE.: the input matrices A and B are lower triangular.
!&gt; </pre>
<p><i>A1</i></p>

<pre>!&gt;          A1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>A2</i></p>

<pre>!&gt;          A2 is COMPLEX*16
!&gt; </pre>
<p><i>A3</i></p>

<pre>!&gt;          A3 is DOUBLE PRECISION
!&gt;          On entry, A1, A2 and A3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix A.
!&gt; </pre>
<p><i>B1</i></p>

<pre>!&gt;          B1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>B2</i></p>

<pre>!&gt;          B2 is COMPLEX*16
!&gt; </pre>
<p><i>B3</i></p>

<pre>!&gt;          B3 is DOUBLE PRECISION
!&gt;          On entry, B1, B2 and B3 are elements of the input 2-by-2
!&gt;          upper (lower) triangular matrix B.
!&gt; </pre>
<p><i>CSU</i></p>

<pre>!&gt;          CSU is DOUBLE PRECISION
!&gt; </pre>
<p><i>SNU</i></p>

<pre>!&gt;          SNU is COMPLEX*16
!&gt;          The desired unitary matrix U.
!&gt; </pre>
<p><i>CSV</i></p>

<pre>!&gt;          CSV is DOUBLE PRECISION
!&gt; </pre>
<p><i>SNV</i></p>

<pre>!&gt;          SNV is COMPLEX*16
!&gt;          The desired unitary matrix V.
!&gt; </pre>
<p><i>CSQ</i></p>

<pre>!&gt;          CSQ is DOUBLE PRECISION
!&gt; </pre>
<p><i>SNQ</i></p>

<pre>!&gt;          SNQ is COMPLEX*16
!&gt;          The desired unitary matrix Q.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
