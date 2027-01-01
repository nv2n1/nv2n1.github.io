---
title: "gbtf2(3)"
name: "gbtf2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbtf2/"
description: "gbtf2 – gbtf2: triangular factor, level 2"
---

<p>gbtf2 – gbtf2: triangular factor, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgbtf2 (m, n, kl, ku, ab, ldab, ipiv, info) CGBTF2 computes the LU factorization of a general band matrix using the unblocked version of the algorithm. subroutine dgbtf2 (m, n, kl, ku, ab, ldab, ipiv, info) DGBTF2 computes the LU factorization of a general band matrix using the unblocked version of the algorithm. subroutine sgbtf2 (m, n, kl, ku, ab, ldab, ipiv, info) SGBTF2 computes the LU factorization of a general band matrix using the unblocked version of the algorithm. subroutine zgbtf2 (m, n, kl, ku, ab, ldab, ipiv, info) ZGBTF2 computes the LU factorization of a general band matrix using the unblocked version of the algorithm.</p> <h2>Function Documentation</h2> <h3>subroutine cgbtf2 (integer m, integer n, integer kl, integer ku, complex, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CGBTF2</b> computes the LU factorization of a general band matrix using the unblocked version of the algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGBTF2 computes an LU factorization of a complex m-by-n band matrix
!&gt; A using partial pivoting with row interchanges.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(kl+ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, details of the factorization: U is stored as an
!&gt;          upper triangular band matrix with KL+KU superdiagonals in
!&gt;          rows 1 to KL+KU+1, and the multipliers used during the
!&gt;          factorization are stored in rows KL+KU+2 to 2*KL+KU+1.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = +i, U(i,i) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  M = N = 6, KL = 2, KU = 1:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *    *    +    +    +       *    *    *   u14  u25  u36
!&gt;      *    *    +    +    +    +       *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;     a21  a32  a43  a54  a65   *      m21  m32  m43  m54  m65   *
!&gt;     a31  a42  a53  a64   *    *      m31  m42  m53  m64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine; elements marked
!&gt;  + need not be set on entry, but are required by the routine to store
!&gt;  elements of U, because of fill-in resulting from the row
!&gt;  interchanges.
!&gt; </pre> <h3>subroutine dgbtf2 (integer m, integer n, integer kl, integer ku, double precision, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DGBTF2</b> computes the LU factorization of a general band matrix using the unblocked version of the algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGBTF2 computes an LU factorization of a real m-by-n band matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(kl+ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, details of the factorization: U is stored as an
!&gt;          upper triangular band matrix with KL+KU superdiagonals in
!&gt;          rows 1 to KL+KU+1, and the multipliers used during the
!&gt;          factorization are stored in rows KL+KU+2 to 2*KL+KU+1.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = +i, U(i,i) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  M = N = 6, KL = 2, KU = 1:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *    *    +    +    +       *    *    *   u14  u25  u36
!&gt;      *    *    +    +    +    +       *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;     a21  a32  a43  a54  a65   *      m21  m32  m43  m54  m65   *
!&gt;     a31  a42  a53  a64   *    *      m31  m42  m53  m64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine; elements marked
!&gt;  + need not be set on entry, but are required by the routine to store
!&gt;  elements of U, because of fill-in resulting from the row
!&gt;  interchanges.
!&gt; </pre> <h3>subroutine sgbtf2 (integer m, integer n, integer kl, integer ku, real, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SGBTF2</b> computes the LU factorization of a general band matrix using the unblocked version of the algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGBTF2 computes an LU factorization of a real m-by-n band matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(kl+ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, details of the factorization: U is stored as an
!&gt;          upper triangular band matrix with KL+KU superdiagonals in
!&gt;          rows 1 to KL+KU+1, and the multipliers used during the
!&gt;          factorization are stored in rows KL+KU+2 to 2*KL+KU+1.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = +i, U(i,i) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  M = N = 6, KL = 2, KU = 1:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *    *    +    +    +       *    *    *   u14  u25  u36
!&gt;      *    *    +    +    +    +       *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;     a21  a32  a43  a54  a65   *      m21  m32  m43  m54  m65   *
!&gt;     a31  a42  a53  a64   *    *      m31  m42  m53  m64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine; elements marked
!&gt;  + need not be set on entry, but are required by the routine to store
!&gt;  elements of U, because of fill-in resulting from the row
!&gt;  interchanges.
!&gt; </pre> <h3>subroutine zgbtf2 (integer m, integer n, integer kl, integer ku, complex*16, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZGBTF2</b> computes the LU factorization of a general band matrix using the unblocked version of the algorithm.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGBTF2 computes an LU factorization of a complex m-by-n band matrix
!&gt; A using partial pivoting with row interchanges.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(kl+ku+1+i-j,j) = A(i,j) for max(1,j-ku)&lt;=i&lt;=min(m,j+kl)
!&gt;
!&gt;          On exit, details of the factorization: U is stored as an
!&gt;          upper triangular band matrix with KL+KU superdiagonals in
!&gt;          rows 1 to KL+KU+1, and the multipliers used during the
!&gt;          factorization are stored in rows KL+KU+2 to 2*KL+KU+1.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;          The leading dimension of the array AB.  LDAB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = +i, U(i,i) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The band storage scheme is illustrated by the following example, when
!&gt;  M = N = 6, KL = 2, KU = 1:
!&gt;
!&gt;  On entry:                       On exit:
!&gt;
!&gt;      *    *    *    +    +    +       *    *    *   u14  u25  u36
!&gt;      *    *    +    +    +    +       *    *   u13  u24  u35  u46
!&gt;      *   a12  a23  a34  a45  a56      *   u12  u23  u34  u45  u56
!&gt;     a11  a22  a33  a44  a55  a66     u11  u22  u33  u44  u55  u66
!&gt;     a21  a32  a43  a54  a65   *      m21  m32  m43  m54  m65   *
!&gt;     a31  a42  a53  a64   *    *      m31  m42  m53  m64   *    *
!&gt;
!&gt;  Array elements marked * are not used by the routine; elements marked
!&gt;  + need not be set on entry, but are required by the routine to store
!&gt;  elements of U, because of fill-in resulting from the row
!&gt;  interchanges.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
