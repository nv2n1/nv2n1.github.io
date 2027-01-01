---
title: "laqr1(3)"
name: "laqr1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqr1/"
description: "laqr1 – laqr1: step in hseqr"
---

<p>laqr1 – laqr1: step in hseqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqr1 (n, h, ldh, s1, s2, v) CLAQR1 sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts. subroutine dlaqr1 (n, h, ldh, sr1, si1, sr2, si2, v) DLAQR1 sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts. subroutine slaqr1 (n, h, ldh, sr1, si1, sr2, si2, v) SLAQR1 sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts. subroutine zlaqr1 (n, h, ldh, s1, s2, v) ZLAQR1 sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts.</p> <h2>Function Documentation</h2> <h3>subroutine claqr1 (integer n, complex, dimension( ldh, * ) h, integer ldh, complex s1, complex s2, complex, dimension( * ) v)</h3>
<p><b>CLAQR1</b> sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      Given a 2-by-2 or 3-by-3 matrix H, CLAQR1 sets v to a
!&gt;      scalar multiple of the first column of the product
!&gt;
!&gt;      (*)  K = (H - s1*I)*(H - s2*I)
!&gt;
!&gt;      scaling to avoid overflows and most underflows.
!&gt;
!&gt;      This is useful for starting double implicit shift bulges
!&gt;      in the QR algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;              Order of the matrix H. N must be either 2 or 3.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;              The 2-by-2 or 3-by-3 matrix H in (*).
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;              The leading dimension of H as declared in
!&gt;              the calling procedure.  LDH &gt;= N
!&gt; </pre>
<p><i>S1</i></p>

<pre>!&gt;          S1 is COMPLEX
!&gt; </pre>
<p><i>S2</i></p>

<pre>!&gt;          S2 is COMPLEX
!&gt;
!&gt;          S1 and S2 are the shifts defining K in (*) above.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (N)
!&gt;              A scalar multiple of the first column of the
!&gt;              matrix K in (*).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h3>subroutine dlaqr1 (integer n, double precision, dimension( ldh, * ) h, integer ldh, double precision sr1, double precision si1, double precision sr2, double precision si2, double precision, dimension( * ) v)</h3>
<p><b>DLAQR1</b> sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      Given a 2-by-2 or 3-by-3 matrix H, DLAQR1 sets v to a
!&gt;      scalar multiple of the first column of the product
!&gt;
!&gt;      (*)  K = (H - (sr1 + i*si1)*I)*(H - (sr2 + i*si2)*I)
!&gt;
!&gt;      scaling to avoid overflows and most underflows. It
!&gt;      is assumed that either
!&gt;
!&gt;              1) sr1 = sr2 and si1 = -si2
!&gt;          or
!&gt;              2) si1 = si2 = 0.
!&gt;
!&gt;      This is useful for starting double implicit shift bulges
!&gt;      in the QR algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;              Order of the matrix H. N must be either 2 or 3.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;              The 2-by-2 or 3-by-3 matrix H in (*).
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;              The leading dimension of H as declared in
!&gt;              the calling procedure.  LDH &gt;= N
!&gt; </pre>
<p><i>SR1</i></p>

<pre>!&gt;          SR1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SI1</i></p>

<pre>!&gt;          SI1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SR2</i></p>

<pre>!&gt;          SR2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SI2</i></p>

<pre>!&gt;          SI2 is DOUBLE PRECISION
!&gt;              The shifts in (*).
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (N)
!&gt;              A scalar multiple of the first column of the
!&gt;              matrix K in (*).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h3>subroutine slaqr1 (integer n, real, dimension( ldh, * ) h, integer ldh, real sr1, real si1, real sr2, real si2, real, dimension( * ) v)</h3>
<p><b>SLAQR1</b> sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      Given a 2-by-2 or 3-by-3 matrix H, SLAQR1 sets v to a
!&gt;      scalar multiple of the first column of the product
!&gt;
!&gt;      (*)  K = (H - (sr1 + i*si1)*I)*(H - (sr2 + i*si2)*I)
!&gt;
!&gt;      scaling to avoid overflows and most underflows. It
!&gt;      is assumed that either
!&gt;
!&gt;              1) sr1 = sr2 and si1 = -si2
!&gt;          or
!&gt;              2) si1 = si2 = 0.
!&gt;
!&gt;      This is useful for starting double implicit shift bulges
!&gt;      in the QR algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;              Order of the matrix H. N must be either 2 or 3.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;              The 2-by-2 or 3-by-3 matrix H in (*).
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;              The leading dimension of H as declared in
!&gt;              the calling procedure.  LDH &gt;= N
!&gt; </pre>
<p><i>SR1</i></p>

<pre>!&gt;          SR1 is REAL
!&gt; </pre>
<p><i>SI1</i></p>

<pre>!&gt;          SI1 is REAL
!&gt; </pre>
<p><i>SR2</i></p>

<pre>!&gt;          SR2 is REAL
!&gt; </pre>
<p><i>SI2</i></p>

<pre>!&gt;          SI2 is REAL
!&gt;              The shifts in (*).
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (N)
!&gt;              A scalar multiple of the first column of the
!&gt;              matrix K in (*).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h3>subroutine zlaqr1 (integer n, complex*16, dimension( ldh, * ) h, integer ldh, complex*16 s1, complex*16 s2, complex*16, dimension( * ) v)</h3>
<p><b>ZLAQR1</b> sets a scalar multiple of the first column of the product of 2-by-2 or 3-by-3 matrix H and specified shifts.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      Given a 2-by-2 or 3-by-3 matrix H, ZLAQR1 sets v to a
!&gt;      scalar multiple of the first column of the product
!&gt;
!&gt;      (*)  K = (H - s1*I)*(H - s2*I)
!&gt;
!&gt;      scaling to avoid overflows and most underflows.
!&gt;
!&gt;      This is useful for starting double implicit shift bulges
!&gt;      in the QR algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;              Order of the matrix H. N must be either 2 or 3.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;              The 2-by-2 or 3-by-3 matrix H in (*).
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;              The leading dimension of H as declared in
!&gt;              the calling procedure.  LDH &gt;= N
!&gt; </pre>
<p><i>S1</i></p>

<pre>!&gt;          S1 is COMPLEX*16
!&gt; </pre>
<p><i>S2</i></p>

<pre>!&gt;          S2 is COMPLEX*16
!&gt;
!&gt;          S1 and S2 are the shifts defining K in (*) above.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (N)
!&gt;              A scalar multiple of the first column of the
!&gt;              matrix K in (*).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Karen Braman and Ralph Byers, Department of Mathematics, University of Kansas, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
