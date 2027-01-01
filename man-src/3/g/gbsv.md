---
title: "gbsv(3)"
name: "gbsv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbsv/"
description: "gbsv – gbsv: factor and solve"
---

<p>gbsv – gbsv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>subroutine cgbsv (n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info)
CGBSV computes the solution to system of linear equations A * X = B for GB matrices (simple driver) subroutine dgbsv (n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info)
DGBSV computes the solution to system of linear equations A * X = B for GB matrices (simple driver) subroutine sgbsv (n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info)
SGBSV computes the solution to system of linear equations A * X = B for GB matrices (simple driver) subroutine zgbsv (n, kl, ku, nrhs, ab, ldab, ipiv, b, ldb, info)
ZGBSV computes the solution to system of linear equations A * X = B for GB matrices (simple driver)</code></pre> <h2>Function Documentation</h2> <h3>subroutine cgbsv (integer n, integer kl, integer ku, integer nrhs, complex, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CGBSV computes the solution to system of linear equations A * X = B for GB matrices</b> (simple driver)</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGBSV computes the solution to a complex system of linear equations
!&gt; A * X = B, where A is a band matrix of order N with KL subdiagonals
!&gt; and KU superdiagonals, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as A = L * U, where L is a product of permutation
!&gt; and unit lower triangular matrices with KL subdiagonals, and U is
!&gt; upper triangular with KL+KU superdiagonals.  The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(KL+KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+KL)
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

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and the solution has not been computed.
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
!&gt;  elements of U because of fill-in resulting from the row interchanges.
!&gt; </pre> <h3>subroutine dgbsv (integer n, integer kl, integer ku, integer nrhs, double precision, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DGBSV computes the solution to system of linear equations A * X = B for GB matrices</b> (simple driver)</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGBSV computes the solution to a real system of linear equations
!&gt; A * X = B, where A is a band matrix of order N with KL subdiagonals
!&gt; and KU superdiagonals, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as A = L * U, where L is a product of permutation
!&gt; and unit lower triangular matrices with KL subdiagonals, and U is
!&gt; upper triangular with KL+KU superdiagonals.  The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(KL+KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+KL)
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

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and the solution has not been computed.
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
!&gt;  elements of U because of fill-in resulting from the row interchanges.
!&gt; </pre> <h3>subroutine sgbsv (integer n, integer kl, integer ku, integer nrhs, real, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SGBSV computes the solution to system of linear equations A * X = B for GB matrices</b> (simple driver)</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGBSV computes the solution to a real system of linear equations
!&gt; A * X = B, where A is a band matrix of order N with KL subdiagonals
!&gt; and KU superdiagonals, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as A = L * U, where L is a product of permutation
!&gt; and unit lower triangular matrices with KL subdiagonals, and U is
!&gt; upper triangular with KL+KU superdiagonals.  The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(KL+KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+KL)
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

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and the solution has not been computed.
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
!&gt;  elements of U because of fill-in resulting from the row interchanges.
!&gt; </pre> <h3>subroutine zgbsv (integer n, integer kl, integer ku, integer nrhs, complex*16, dimension( ldab, * ) ab, integer ldab, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZGBSV computes the solution to system of linear equations A * X = B for GB matrices</b> (simple driver)</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGBSV computes the solution to a complex system of linear equations
!&gt; A * X = B, where A is a band matrix of order N with KL subdiagonals
!&gt; and KU superdiagonals, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as A = L * U, where L is a product of permutation
!&gt; and unit lower triangular matrices with KL subdiagonals, and U is
!&gt; upper triangular with KL+KU superdiagonals.  The factored form of A
!&gt; is then used to solve the system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;          On entry, the matrix A in band storage, in rows KL+1 to
!&gt;          2*KL+KU+1; rows 1 to KL of the array need not be set.
!&gt;          The j-th column of A is stored in the j-th column of the
!&gt;          array AB as follows:
!&gt;          AB(KL+KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+KL)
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

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and the solution has not been computed.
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
!&gt;  elements of U because of fill-in resulting from the row interchanges.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
